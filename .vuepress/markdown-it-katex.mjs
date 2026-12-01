/**
 * markdown-it 插件：构建期把 LaTeX 公式渲染成 KaTeX HTML。
 *
 * 为什么不用客户端渲染：VuePress 会把 <div class="math-block">…$$…$$</div>
 * 当成 HTML block 原样输出，静态 HTML 里就只剩 LaTeX 源码；再靠 CDN 上的
 * auto-render 脚本在浏览器里补救，一旦网络不通或脚本未加载，页面上就是一串
 * 纯文本。这里改成在 Node 构建期直接调用 KaTeX 渲染，产物 HTML 里就是成品
 * 公式（同时保留 MathML，便于无障碍阅读与复制）。
 *
 * 实现方式：注册 block / inline 两条规则，而不是在 core rule 里改写
 * state.src —— 改写 src 会让 markdown-it 的内部插件（链接引用、页眉提取等）
 * 看到与源码不一致的文本，进而让构建产物异常。
 *
 * 资源取自本地 .vuepress/public/katex/（katex.min.js + katex.min.css + fonts），
 * 不依赖任何 CDN。
 */
import { createRequire } from 'module'

const MACROS = {
  '\\RR': '\\mathbb{R}',
  '\\degC': '{^{\\circ}\\mathrm{C}}',
}

const escapeHtml = (s) =>
  s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')

/**
 * 生成 markdown-it 插件。
 * @param {string} katexPath katex.min.js 的绝对路径
 */
export function createKatexPlugin(katexPath) {
  const require = createRequire(import.meta.url)
  const katex = require(katexPath)

  const OPTIONS = {
    throwOnError: false,
    strict: false,
    trust: false,
    macros: MACROS,
  }

  /** 渲染一段 LaTeX；失败时退回原文，保证不丢内容。 */
  const render = (tex, displayMode) => {
    try {
      return katex.renderToString(tex, { ...OPTIONS, displayMode })
    } catch (e) {
      return escapeHtml(tex)
    }
  }

  const blockHtml = (tex) => `<div class="math-block">${render(tex, true)}</div>`

  // ------------------------------------------------------------------
  // 块级公式：$$ … $$（可跨行）
  // ------------------------------------------------------------------
  const blockRule = (state, startLine, endLine, silent) => {
    const pos = state.bMarks[startLine] + state.tShift[startLine]
    const max = state.eMarks[startLine]

    // 缩进 4 空格以上是代码块，不处理
    if (state.sCount[startLine] - state.blkIndent >= 4) return false

    const first = state.src.slice(pos, max)
    if (first.trim().slice(0, 2) !== '$$') return false

    // 形式一：$$ 与内容同一行
    const inline = first.match(/^\$\$(.*?)\$\$\s*$/)
    if (inline) {
      if (!silent) {
        const token = state.push('html_block', '', 0)
        token.content = blockHtml(inline[1])
        token.map = [startLine, startLine + 1]
      }
      state.line = startLine + 1
      return true
    }

    // 形式二：$$ 单独一行，内容在后续行，直到收尾的 $$
    if (first.trim() !== '$$') return false

    const content = []
    let nextLine = startLine + 1
    let closed = false
    while (nextLine < endLine) {
      const lineStart = state.bMarks[nextLine] + state.tShift[nextLine]
      const lineMax = state.eMarks[nextLine]
      const text = state.src.slice(lineStart, lineMax)
      if (text.trim() === '$$') {
        closed = true
        break
      }
      content.push(text)
      nextLine++
    }
    if (!closed) return false

    if (!silent) {
      const token = state.push('html_block', '', 0)
      token.content = blockHtml(content.join('\n').trim())
      token.map = [startLine, nextLine + 1]
    }
    state.line = nextLine + 1
    return true
  }

  // ------------------------------------------------------------------
  // 行内公式：$…$
  // ------------------------------------------------------------------
  const inlineRule = (state, silent) => {
    const start = state.pos
    const src = state.src
    const max = state.posMax

    if (src.charCodeAt(start) !== 0x24 /* $ */) return false
    if (start + 1 >= max) return false
    // $ 后不能紧跟空白
    if (/\s/.test(src[start + 1])) return false

    let close = -1
    for (let i = start + 1; i < max; i++) {
      const code = src.charCodeAt(i)
      if (code === 0x5c /* \ */) {
        i++
        continue
      }
      if (code === 0x0a /* newline */) break
      if (code === 0x24 /* $ */) {
        close = i
        break
      }
    }
    if (close < 0 || close === start + 1) return false
    // 收尾的 $ 前不能是空白
    if (/\s/.test(src[close - 1])) return false

    if (!silent) {
      const token = state.push('html_inline', '', 0)
      token.content = render(src.slice(start + 1, close), false)
    }
    state.pos = close + 1
    return true
  }

  return function markdownItKatex(md) {
    md.block.ruler.before('paragraph', 'katex_block', blockRule)
    // 行内公式（$…$）默认不启用：站内其它模块的正文与输出里存在 '$schema'、
    // "'$...$'" 这类普通文本，启用后会被误判为公式。确有需要时再打开下面这行。
    // md.inline.ruler.before('text', 'katex_inline', inlineRule)
    void inlineRule
  }
}

export default createKatexPlugin

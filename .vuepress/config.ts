import { defineUserConfig } from "vuepress";
import recoTheme from "./theme"; // 自定义主题
import { viteBundler } from '@vuepress/bundler-vite'
import { resolve } from 'path'
import { createKatexPlugin } from './markdown-it-katex.mjs'
//import { webpackBundler } from '@vuepress/bundler-webpack'

// 构建期把 LaTeX 公式渲染成 KaTeX HTML：产物 HTML 里直接就是成品公式，
// 不依赖浏览器端脚本与任何 CDN（详见 ./markdown-it-katex.mjs）。
const katexPath = resolve(__dirname, './vendor/katex/katex.min.js').replace(/\\/g, '/')

export default defineUserConfig({
  bundler: viteBundler(),
  // app 级 hook：在 markdown-it 实例上挂载 KaTeX 插件
  extendsMarkdown: (md) => {
    md.use(createKatexPlugin(katexPath))
  },
  head: [
    ['link', { rel: 'stylesheet', href: '/katex/katex.min.css' }]
  ],
  locales: {
    '/': {
      lang: 'en-US',
      title: "GMA for Python",
      description: "Geographic and Meteorological Analysis",
    },
  },
  // bundler: webpackBundler(),

  theme: recoTheme({
    locales: {
      '/': {
        selectLanguageName: 'English',
        logo: "/logo.svg",
        author: "Luo_Suppe",
        authorAvatar: "/Luo.jpg",

        // docsBranch: "main",
        // docsDir: "example",
        // lastUpdatedText: "",
        // series 为原 sidebar

        series: require('./config/sidebar.js'),
        navbar: require('./config/navbar.js'),
        bulletin: require('./config/bulletin.js'),
      },
    },
  }),
});

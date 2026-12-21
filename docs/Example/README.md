---
title: Example
date: 2026-12-22
---

这些示例把 `gma.carto` 的几块能力摆成可以直接运行的脚本：每张卡片点进去是一个独立脚本
和它画出来的图，跑一次就能复现。装饰类的三张目录（指北针、比例尺、标记形状）建议和
[StyleLab](/docs/UserGuide/carto/StyleLab.html) 一起看：实验室里调参数看效果，示例里抄完整写法。

## Frames and layers

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/china_overview.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/china_overview.png" alt="China overview" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">China overview</span></a>
<a href="/docs/Example/world_layers.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/world_layers.png" alt="World layers" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">World layers</span></a>
</div>

## Decorations

<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:14px 0 26px;">
<a href="/docs/Example/compass_catalog.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/compass_catalog.png" alt="Compass catalog" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">Compass catalog</span></a>
<a href="/docs/Example/scalebar_catalog.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/scalebar_catalog.png" alt="Scale bar catalog" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">Scale bar catalog</span></a>
<a href="/docs/Example/marker_catalog.html" style="display:block;border:1px solid #E3E6EC;border-radius:10px;overflow:hidden;text-decoration:none;background:#fff;"><img src="/example/marker_catalog.png" alt="Marker catalog" style="display:block;width:100%;"><span style="display:block;padding:10px 12px;font-size:14px;color:#303540;">Marker catalog</span></a>
</div>

---

脚本都在仓库的 `examples/` 目录。`python examples/<name>.py` 重跑单个示例，
`python examples/make_thumbs.py` 重新生成卡片图。

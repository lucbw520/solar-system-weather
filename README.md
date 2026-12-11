# 太阳系天气

太阳系天气 APP：主要星球 11 个（太阳、水星、金星、地球、月球、火星、木星、土星、天王星、海王星、冥王星）+ 卫星 23 颗的天气页面。

- 地球：自动定位（GPS → IP 定位 → 手动选城市），Open-Meteo 实时天气
- 其他天体：基于真实天文周期（自转昼夜、公转季节）推算的模拟天气，逐小时变化
- 真实纹理 3D 球体（WebGL），点球体放大拖动旋转
- 适配手机 / 平板 / 桌面宽屏

## 结构

- `index.html` — 应用代码（约150KB，纹理在 assets/tex/ 本地文件按需懒加载）
- `assets/tex/` — 高清纹理（主要天体4096、卫星2048）
- `android/` — 安卓 WebView 封装工程（AndroidManifest、MainActivity、图标、assets/index.html）

## 版权

开发者：Blue，QQ：88619548

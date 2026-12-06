# 课时 1 的两条视频

课时 1 有两条视频，一条由本仓生成、随课件上站，一条从外部源站抓取留档、不上站。

## guide.mp4（上站）

`../assets/guide.mp4`，26.8 秒，竖版 1080×1920，无音轨，约 1.2 MB。

- 8 幕：封面 → 本课终点 → 五步（打开 / 复制那句话 / 回车等它跑 / 复制链接 / 发群里）→ 成品截图 → 收尾
- 由 `slides.html` 的 8 幕文案渲染，`render.sh` 逐幕 headless 截图后交给 ffmpeg 加缓推与淡入淡出
- 只认这套生成方式：改文案改 `slides.html`，改每幕时长跑 `SECS="3 3.2 3 3.6 3.6 3.4 3.6 3.4" ./render.sh`
- 竖版尺寸对齐手机，课时页可投屏，学员也能直接发到自己的账号上

## demo.mp4（不上站）

`../demo.mp4`，40.3 秒，横版 1406×640，H.264 + AAC，约 3.5 MB。

一条有人声与画面的演示片，四步推进：需求 → 改进意见 → 迭代 → 上线。它比 `guide.mp4` 更像成品演示，但不随课件的 `assets/` 上站——3.5 MB 进站点不划算，要用时单独发。

- 来源：`https://ai-coding-course-video.app.workbuddy.host/?sharecode=PPYKEOT23T`
- 分享码：`PPYKEOT23T`
- 抓取：2026-12-06
- 重抓命令（源站对不带分享码的直连回 403）：

```sh
curl -A '<browser UA>' 'https://ai-coding-course-video.app.workbuddy.host/video.mp4?sharecode=PPYKEOT23T' -o demo.mp4
```

`demo-page.html` 是源站那个视频页的源码，原样存一份，`video` 的 `src` 指向同目录的 `video.mp4`——与现在的 `demo.mp4` 文件名不同，直接打开会放不出片，只作页面结构留档。

本地预览这条片子要用**支持 Range 的静态服务器**（`npx serve`、`vite preview`、OSS/CDN 都行）；`python -m http.server` 对分段请求回 200 并吐全量，播放器会一直转圈。

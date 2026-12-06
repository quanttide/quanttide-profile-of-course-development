# 氛围编程课程（量潮课堂 · AI编程）

一节课的视频页归档：**从一句话，到一款能玩的游戏**。

## 这是什么

一份可离线打开的课程视频页源码。不是课时，也不是课件——它是对外分享出去的那一页，归档在这里做教材留底。

- 来源：<https://ai-coding-course-video.app.workbuddy.host/?sharecode=PPYKEOT23T>
- 分享码：`PPYKEOT23T`
- 抓取：2026-12-06
- 文件：`index.html`（2.2 KB，原样）、`video.mp4`（3.5 MB，40 秒；H.264 + mp4，ffprobe 读时长 40.30 秒，字节数与源站 `content-length` 一致）

## 页面结构

一张标题加一段演示视频，视频下面四个步骤横排：

| 步骤 | 在这一节里做什么 |
|---|---|
| 需求 | 一句话起手，说清要什么 |
| 改进意见 | 对着做出来的东西挑问题 |
| 迭代 | 按意见改，不是推倒重来 |
| 上线 | 能给别人玩的成品 |

四步对上前面的 vibe-coding 主线：学生从说一句话开始，靠一轮轮反馈把东西做成能用的形态。

## 怎么用

直接用浏览器打开 `index.html` 即可，无需构建、无外部依赖——`video` 的 `src` 指向同目录的 `video.mp4`。

起本地预览要用**支持 Range 的静态服务器**（`npx serve`、`vite preview`、或部署到 OSS/CDN 都行）。Python 的 `python -m http.server` 不支持 Range，实测对分段请求回 200 并吐全量 3.6 MB，播放器会一直转圈。

重新抓取时注意：源站对不带分享码的直连返回 403，视频必须带查询参数取，否则拿不到。

播放验证的边界：归档时在无头浏览器里两次都停在 `readyState 0`（媒体解码不可用），没能亲眼看到画面；文件完整性以 ffprobe 元数据与源站 `content-length` 为准。在正常桌面浏览器里应当可直接播。

```sh
curl -A '<browser UA>' 'https://ai-coding-course-video.app.workbuddy.host/video.mp4?sharecode=PPYKEOT23T' -o video.mp4
```

## 待定

- 这条路径是三层（`quanttide-tech/qtclass/vibe-coding`），与 `data/profile/README.md`「目录结构」正本写的「课程在根下一层」不一致。要么更新正本支持分层，要么把课程挪回根下一层——定下之前别再往这里加第二个课程。

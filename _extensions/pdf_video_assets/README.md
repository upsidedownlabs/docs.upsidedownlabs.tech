# PDF video previews

These local JPEGs correspond to the documents’ YouTube videos. The source for each is `https://i.ytimg.com/vi/VIDEO_ID/mqdefault.jpg`; the filename contains the exact video ID. Each preview has a contrasting play icon in its lower-left corner. The generic play tile is for new videos without a bundled still. No network access or image processing is required at build time.

When adding a video, add its 320 × 180 JPEG as `pdf-video-VIDEO_ID.jpg` here, including a visible play icon. Keep this directory outside the website’s `_static` tree.

Sent: 2026-11-30 12:02 ET

# Per-picture quality, M01 (Chromium, *sim* outputs)

| slide | picture | source | Default (px, dpi, SSIM/PSNR, fmt) | Medium | Strong |
|---|---|---|---|---|---|
| slide1 | Picture 2 | image1.jpg JPEG [4000, 3000] 667 dpi | [1320, 990] · 220 dpi · 0.9176/35.43 dB · JPEG | [900, 675] · 150 dpi · 0.8769/32.25 dB · JPEG | [660, 495] · 110 dpi · 0.8339/29.89 dB · JPEG |
| slide1 | Picture 3 | image2.jpg JPEG [3840, 2160] 698 dpi | [1210, 681] · 220 dpi · 0.9891/49.07 dB · JPEG | [825, 464] · 150 dpi · 0.9908/48.72 dB · JPEG | [605, 340] · 110 dpi · 0.9905/47.09 dB · JPEG |
| slide2 | Picture 2 | image1.jpg JPEG [4000, 3000] 2000 dpi | [1320, 990] · 660 dpi · 0.9176/35.43 dB · JPEG | [900, 675] · 450 dpi · 0.8769/32.25 dB · JPEG | [660, 495] · 330 dpi · 0.8339/29.89 dB · JPEG |
| slide2 | Picture 3 | image3.png PNG [3840, 2160] 427 dpi | [1980, 1114] · 220 dpi · 0.9977/56.29 dB · PNG | [1350, 759] · 150 dpi · 0.9861/47.87 dB · JPEG | [990, 557] · 110 dpi · 0.9873/47.81 dB · JPEG |
| slide3 | Picture 2 | image4.png PNG [2000, 2000] 667 dpi | unchanged | [450, 450] · 150 dpi · 0.9947/39.61 dB · PNG | [330, 330] · 110 dpi · 0.9929/38.32 dB · PNG |
| slide3 | Picture 3 | image5.png PNG [1200, 800] 300 dpi | unchanged | unchanged | unchanged |
| slide3 | ColourKey | image6.png PNG [2000, 1200] 500 dpi | unchanged | unchanged | unchanged |
| slide4 | Picture 2 | image7.jpg JPEG [4000, 3000] 1000 dpi | unchanged | unchanged | unchanged |
| slide4 | Picture 3 | image8.jpg JPEG [3000, 2000] 750 dpi | [880, 587] · 220 dpi · 0.8904/32.28 dB · JPEG | [600, 400] · 150 dpi · 0.8456/29.91 dB · JPEG | [440, 293] · 110 dpi · 0.7967/28.54 dB · JPEG |
| slide4 | Picture 4 | image9.bmp BMP [1500, 1000] 375 dpi | [880, 587] · 220 dpi · 0.9751/41.02 dB · PNG | [600, 400] · 150 dpi · 0.8584/30.58 dB · JPEG | [440, 293] · 110 dpi · 0.8202/29.71 dB · JPEG |
| slide5 | Picture 2 | image10.jpg JPEG [3000, 1000] 250 dpi | [2640, 880] · 220 dpi · 0.9526/38.54 dB · JPEG | [1800, 600] · 150 dpi · 0.9076/33.97 dB · JPEG | [1320, 440] · 110 dpi · 0.8826/31.18 dB · JPEG |
| slide6 | Picture 2 | image11.wmf None None None dpi | unchanged | unchanged | unchanged |
| slide6 | SVGPIC | image12.png PNG [800, 600] 267 dpi | unchanged | [450, 338] · 150 dpi · 0.9835/36.99 dB · JPEG | [330, 248] · 110 dpi · 0.9716/34.55 dB · JPEG |
| slide6 | Picture 4 | image13.gif GIF [600, 400] 240 dpi | unchanged | unchanged | unchanged |
| slide6 | Picture 5 | image14.tiff TIFF [2000, 1500] 667 dpi | unchanged | unchanged | unchanged |
| slide7 | clip.mp4 | image15.jpg JPEG [1280, 720] 213 dpi | [1280, 720] · 213 dpi · 0.8711/35.3 dB · JPEG | [900, 506] · 150 dpi · 0.8697/33.0 dB · JPEG | [660, 371] · 110 dpi · 0.8402/30.67 dB · JPEG |
| slide7 | tone.mp3 | image16.png PNG [120, 55] 120 dpi | unchanged | unchanged | unchanged |
| slide8 | (background) | tile123.jpeg JPEG [1600, 1600] None dpi | [1600, 1600] · None dpi · 0.8787/36.59 dB · JPEG | [1600, 1600] · None dpi · 0.8638/35.68 dB · JPEG | [1467, 1467] · None dpi · 0.858/34.75 dB · JPEG |

SSIM/PSNR: source resized to the output size (Lanczos), alpha composited on white. Synthetic photos have fine noise, so SSIM is lower than on real photos (wallpaper photo: 0.99).

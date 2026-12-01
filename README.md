# Hongguo Downloader V2 starter

- Responsive share-link inspector for public `novelquickapp.com` pages.
- Episode manager for user-provided authorized HTTPS MP4 URLs.
- Individual open/download links.

Automatic Hongguo episode extraction, MP4 stream extraction, batch downloading, and DRM/login/paywall bypass are not implemented or verified. A share-page title/description does not prove public media access. Only use media you own or are authorized to download.

Deploy on Render as Python Web Service:
Build: `pip install -r requirements.txt`
Start: `gunicorn app:app`
Keep `templates/index.html` in the `templates` folder.

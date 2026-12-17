# Instagram for Business: video guide

**Video:** [`instagram-for-business-guide.mp4`](instagram-for-business-guide.mp4). It is 4.5 minutes long, vertical 1080×1920 with voice-over and subtitles, and it can be posted as a Reel as-is.

## Set up your business account (quick checklist)

1. **Create the account.** Install Instagram, then tap *Create new account*. Sign up with a **business** email or phone number. Pick a username that matches your brand, and use your logo (at least 320×320 px) as the profile photo.
2. **Switch to Professional.** Go to *Profile → Menu → Settings and privacy → Account type and tools → Switch to professional account*. Choose a category, pick **Business**, add your contact info, and connect your Facebook Page if you have one (you need it for ads and Meta Business Suite).
3. **Optimize the profile.** Put a keyword in the Name field ("Bloom Bakery | Custom Cakes"). Write a 150-character bio that says what you do, who it's for, and what to do next. Add up to 5 links, action buttons, and Story Highlights.
4. **Plan the content.** Pick 3–4 pillars (educate, entertain, inspire, promote). Aim for 80% value and 20% selling. Make a brand kit with your colors, fonts, and templates.
5. **Use the right sizes.** Feed posts are 1080×1350 (4:5). Carousels hold up to 20 slides. Reels and Stories are 1080×1920 (9:16).
6. **Publish.** Tap **+**, choose Post, Reel or Story, then pick your media and edit it. Write the caption, tag people, and add a location. Under *Advanced settings* you can add alt text or schedule the post. Then tap **Share**.
7. **Write the caption.** Start with a hook, then give value, then a call to action. Add 3–5 relevant hashtags.
8. **Stay consistent.** Post 3–5 times a week, add Stories most days, and reply to comments and DMs within the first hour.
9. **Measure.** Check Insights every week (reach, saves, shares, follows). Do more of what works, and plan ahead in Meta Business Suite.

Instagram moves menus around now and then. If a menu name doesn't match, search for it in *Settings and privacy*.

## Rebuild or edit the video

Edit the text and narration in `content.py`, then run:

```bash
pip install piper-tts pillow numpy   # also needs ffmpeg
python3 make_video.py                # downloads the Piper voice (~60 MB) on first run
```

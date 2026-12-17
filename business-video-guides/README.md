# Business video guides: Instagram & YouTube

Narrated tutorial videos, each with subtitles burned in:

| Video | Format | Length |
|---|---|---|
| [`instagram-for-business-guide.mp4`](instagram-for-business-guide.mp4) | Vertical 1080×1920 (Reel-ready) | 4:32 |
| [`youtube-for-business-guide.mp4`](youtube-for-business-guide.mp4) | Landscape 1920×1080 | 4:44 |
| [`instagram-for-business-guide-hindi.mp4`](instagram-for-business-guide-hindi.mp4) | Vertical, **Hindi/Urdu voice-over** | 6:20 |
| [`youtube-for-business-guide-hindi.mp4`](youtube-for-business-guide-hindi.mp4) | Landscape, **Hindi/Urdu voice-over** | 6:33 |

The Hindi versions show exactly the same screens as the English ones (English text and English subtitles); only the narration is in everyday Hindustani, so Hindi and Urdu speakers can both follow it. The Hindi YouTube video has its own [chapter list](youtube-for-business-chapters-hindi.txt) because its timings are different. It can use the same thumbnail.

For YouTube there is also a [thumbnail](youtube-for-business-thumbnail.png) (1280×720) and a [chapter list](youtube-for-business-chapters.txt) to paste into the video description.

---

## Instagram: set up your business account

1. **Create the account.** Install Instagram, then tap *Create new account*. Sign up with a **business** email or phone number. Pick a username that matches your brand, and use your logo (at least 320×320 px) as the profile photo.
2. **Switch to Professional.** Go to *Profile → Menu → Settings and privacy → Account type and tools → Switch to professional account*. Choose a category, pick **Business**, add your contact info, and connect your Facebook Page if you have one (you need it for ads and Meta Business Suite).
3. **Optimize the profile.** Put a keyword in the Name field ("Bloom Bakery | Custom Cakes"). Write a 150-character bio that says what you do, who it's for, and what to do next. Add up to 5 links, action buttons, and Story Highlights.
4. **Plan the content.** Pick 3–4 pillars (educate, entertain, inspire, promote). Aim for 80% value and 20% selling. Make a brand kit with your colors, fonts, and templates.
5. **Use the right sizes.** Feed posts are 1080×1350 (4:5). Carousels hold up to 20 slides. Reels and Stories are 1080×1920 (9:16).
6. **Publish.** Tap **+**, choose Post, Reel or Story, then pick your media and edit it. Write the caption, tag people, and add a location. Under *Advanced settings* you can add alt text or schedule the post. Then tap **Share**.
7. **Write the caption.** Start with a hook, then give value, then a call to action. Add 3–5 relevant hashtags.
8. **Stay consistent.** Post 3–5 times a week, add Stories most days, and reply to comments and DMs within the first hour.
9. **Measure.** Check Insights every week (reach, saves, shares, follows). Do more of what works, and plan ahead in Meta Business Suite.

## YouTube: set up your business channel

1. **Create the channel.** Sign in with a business Google account. Go to *Settings → Add or manage your channels → Create a channel*. This makes a **Brand Account**, so you can add team members later. Use your business name, pick a matching @handle, and **verify your phone number** (this unlocks videos over 15 minutes, custom thumbnails, and live streaming).
2. **Brand it.** In *YouTube Studio → Customization*, add your logo (800×800 px) and a banner (2560×1440 px, with text in the center safe area). Write a description that says who you help, includes keywords, and gives your upload schedule. Add links, a contact email, and a channel trailer.
3. **Plan the content.** Pick 2–3 video types your customers search for (how-tos, demos, FAQs, behind the scenes, customer stories). Find topics with YouTube search suggestions. Mix long videos, which build trust, with Shorts, which help new people find you.
4. **Film & edit.** Your phone is enough: shoot 1080p or 4K in landscape. Use a clip-on mic and face a window for light. Hook viewers in the first 15 seconds. Shorts are vertical 9:16 and can be up to 3 minutes.
5. **Upload.** Go to *Studio → Create → Upload videos*. Add the title, description, and thumbnail. Set the audience to "No, it's not made for kids". Add an end screen and cards, then pick Public or Schedule and click Publish.
6. **Get found.** Put the main keyword first in the title and keep it under 60 characters. The first 2 lines of the description matter most. Make a custom 1280×720 thumbnail, and add chapters that start at 0:00.
7. **Grow.** Keep a schedule (for example, 1 video and 2–3 Shorts a week). Ask people to subscribe after you've helped them. Reply to comments and pin one. Build playlists, and share each video on your other channels.
8. **Measure.** Check *Studio → Analytics* every week: click-through rate, audience retention, and watch time. Use *Test & compare* to try up to 3 thumbnails.
9. **Turn viewers into customers.** Put your website in the description and in a pinned comment, and give one clear call to action per video. Use YouTube Shopping if you're eligible. To earn ad revenue, you need 1,000 subscribers plus 4,000 watch hours in a year (or 10M Shorts views in 90 days).

Apps move menus around now and then. If a menu name doesn't match exactly, search for it in Settings.

### Ready-to-paste YouTube upload details

**Title:** YouTube for Business: Create Your Channel & Upload Your First Video (Step-by-Step)

**Description:**
```
Learn how to create a YouTube channel for your business, set it up for content creation, and upload your first video, step by step.

<paste the contents of youtube-for-business-chapters.txt here>
```

---

## Rebuild or edit the videos

The text and narration are in `content_instagram.py` and `content_youtube.py` (to use your own business name, change the "Bloom Bakery" examples there). The Hindi voice-over lines are in `content_instagram_hi.py` and `content_youtube_hi.py`, one line per on-screen card. Then run:

```bash
pip install piper-tts pillow numpy   # also needs ffmpeg
python3 make_video.py instagram      # or: youtube, instagram_hi, youtube_hi
```

The first run downloads the Piper voice (about 60 MB; the Hindi voice is `hi_IN-priyamvada-medium`).

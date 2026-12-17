"""Slides and narration for the "YouTube for Business" tutorial video.

Same structure as content_instagram.py:
  ("card text", "narration")                 -> numbered card
  ("example", "Label", "body\nlines", "narr") -> example box (left column)
"""

THEME = {
    "orientation": "landscape",         # 1920x1080, standard YouTube video
    "colors": [(214, 31, 52), (246, 76, 52), (255, 166, 61)],
    "out": "youtube-for-business-guide.mp4",
    "thumbnail": "youtube-for-business-thumbnail.png",
    "chapters": "youtube-for-business-chapters.txt",
}

TITLE = {
    "kicker": "STEP-BY-STEP GUIDE",
    "line1": "YouTube",
    "line2": "for Business",
    "sub": "Create your channel, set it up for content creation & upload your first video",
    "narration": (
        "Welcome! In this guide, you'll learn how to create a YouTube channel for "
        "your business, set it up for content creation, upload your first video, "
        "and grow it. Let's get started."
    ),
}

SLIDES = [
    {
        "title": "Create your channel",
        "beats": [
            ("Sign in to YouTube with a business Google account",
             "Go to YouTube and sign in with a Google account. Use one for your business, not your personal account."),
            ("Settings → Add or manage your channels → Create",
             "Open Settings, choose Add or manage your channels, then Create a channel. This makes a Brand Account, so you can add team members later."),
            ("Channel name = your business name",
             "Enter your business name as the channel name."),
            ("Pick a @handle that matches your brand",
             "Choose a handle, the at name people use to find you. Match it to your other social accounts."),
            ("Verify your phone number",
             "Then verify with your phone number. That unlocks videos longer than fifteen minutes, custom thumbnails, and live streaming."),
        ],
    },
    {
        "title": "Brand your channel",
        "beats": [
            ("YouTube Studio → Customization",
             "Open YouTube Studio and go to Customization."),
            ("Profile picture: your logo, 800 × 800 px",
             "Upload your logo as the profile picture, at 800 by 800 pixels."),
            ("Banner: 2560 × 1440 px — keep text in the center",
             "Add a banner at 2560 by 1440 pixels. Keep your text and logo in the center, so it looks right on phones too."),
            ("Description: who you help + keywords + schedule",
             "Write a description that says who you help, includes keywords, and tells people when you upload."),
            ("example", "Example description",
             "Bloom Bakery | Cakes made easy\nCake decorating tips for home bakers.\nNew videos every Tuesday & Friday.\nOrders: bloombakery.in",
             "Then add your website, a contact email, and a short channel trailer for new visitors."),
        ],
    },
    {
        "title": "Plan your content",
        "beats": [
            ("Pick 2–3 video types your customers search for",
             "Plan before you film. Pick two or three video types your customers actually search for."),
            ("How-tos · Demos · FAQs · Behind the scenes · Reviews",
             "Great business formats are how to tutorials, product demos, answers to common questions, behind the scenes, and customer stories."),
            ("Find topics with YouTube search suggestions",
             "Type a topic into YouTube search and look at the suggestions. Those are real searches from real people."),
            ("Mix long videos (trust) + Shorts (discovery)",
             "Plan both long videos and Shorts. Long videos build trust, and Shorts help new people discover you."),
        ],
    },
    {
        "title": "Film & edit",
        "beats": [
            ("Your phone is enough: 1080p or 4K, landscape",
             "You don't need fancy gear. Film on your phone in 1080p or 4K, held sideways for regular videos."),
            ("Audio beats video: get a clip-on mic",
             "Sound matters more than picture. A cheap clip-on microphone makes a huge difference."),
            ("Light: face a window",
             "For lighting, face a window and use soft daylight."),
            ("Hook in 15 seconds · cut the pauses",
             "Start strong. Tell viewers what they'll get in the first fifteen seconds, and cut out the pauses."),
            ("Shorts: vertical 9:16, up to 3 minutes",
             "For Shorts, film vertically. They can be up to three minutes long."),
        ],
    },
    {
        "title": "Upload your video",
        "beats": [
            ("Studio → Create → Upload videos",
             "Now let's upload. In YouTube Studio, click Create, then Upload videos. On your phone, tap the plus button."),
            ("Details: title, description, thumbnail",
             "Add your title, description, and thumbnail."),
            ("Audience: “No, it's not made for kids”",
             "Set the audience. For most business videos, choose no, it's not made for kids."),
            ("Video elements: end screen + cards",
             "In Video elements, add an end screen and cards that point to your next video."),
            ("Visibility: Public or Schedule → Publish",
             "Finally, choose Public, or schedule it for later, and click Publish."),
        ],
    },
    {
        "title": "Get found in search",
        "beats": [
            ("Title: main keyword first, under 60 characters",
             "Put your main keyword near the start of the title, and keep it under sixty characters so it isn't cut off."),
            ("Description: first 2 lines matter most",
             "The first two lines of the description show up in search, so summarize the video there, then add your links."),
            ("Thumbnail: 1280 × 720 px · face + 3–5 big words",
             "Make a custom thumbnail at 1280 by 720 pixels, with a clear face or product and three to five big words."),
            ("example", "Example title + chapters",
             "How to Frost a Cake Smoothly (Beginner Tips)\n0:00 Intro\n0:40 Tools you need\n2:15 Crumb coat\n4:30 Final finish",
             "And add chapters: timestamps in the description, starting at zero. They help viewers jump around, and help you show up in search."),
        ],
    },
    {
        "title": "Grow your audience",
        "beats": [
            ("Be consistent: e.g. 1 video + 2–3 Shorts a week",
             "Consistency wins. For example, post one long video and two or three Shorts every week."),
            ("Ask to subscribe after you deliver value",
             "Ask viewers to subscribe after you've helped them, not in the first few seconds."),
            ("Reply to comments · pin a question",
             "Reply to comments in the first few hours, and pin a comment with a question to start a conversation."),
            ("Group videos into playlists by topic",
             "Group your videos into playlists by topic, so people keep watching."),
            ("Share on Instagram, WhatsApp & your website",
             "And share every video on your other channels, like Instagram, WhatsApp, and your website."),
        ],
    },
    {
        "title": "Measure & improve",
        "beats": [
            ("Studio → Analytics: views, watch time, subs",
             "Every week, open Analytics in YouTube Studio and check views, watch time, and new subscribers."),
            ("Click-through rate → is your thumbnail working?",
             "Click-through rate tells you whether your title and thumbnail make people click."),
            ("Audience retention → where do viewers leave?",
             "Audience retention shows exactly where viewers leave, so you can fix those moments next time."),
            ("Test & compare: try up to 3 thumbnails",
             "Use Test and compare to try up to three thumbnails, and let YouTube pick the winner."),
        ],
    },
    {
        "title": "Turn viewers into customers",
        "beats": [
            ("Website link in description + pinned comment",
             "Put your website link in the description and in a pinned comment."),
            ("Clear call to action: book, buy or visit",
             "Give one clear call to action in every video: book, buy, or visit."),
            ("YouTube Shopping: tag your products (if eligible)",
             "If your channel is eligible, connect your store and tag products with YouTube Shopping."),
            ("Ad revenue: 1,000 subs + 4,000 watch hours",
             "And once you reach one thousand subscribers and four thousand watch hours in a year, or ten million Shorts views in ninety days, you can apply to earn ad revenue."),
        ],
    },
]

RECAP = {
    "title": "Your launch checklist",
    "items": [
        ("Create a Brand Account channel", "Let's recap. Create a Brand Account channel."),
        ("Verify your phone number", "Verify your phone number."),
        ("Logo, banner & description", "Add your logo, banner, and description."),
        ("Plan searchable topics", "Plan topics people search for."),
        ("Hook in the first 15 seconds", "Hook viewers in the first fifteen seconds."),
        ("Keyword titles + thumbnails", "Use keyword titles and custom thumbnails."),
        ("Upload consistently & reply", "Upload consistently and reply to comments."),
        ("Check Analytics weekly", "And check your Analytics every week."),
    ],
}

OUTRO = {
    "line1": "Your first video is",
    "line2": "one click away.",
    "sub": "Save this guide & share it with your team",
    "narration": "Your first video is just one click away. Save this guide, share it with your team, and good luck!",
}

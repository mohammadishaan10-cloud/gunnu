"""Slides and narration for the "Instagram for Business" tutorial video.

Each slide has a title and a list of beats. A beat is one card on screen
plus the line the narrator says while that card appears.
  ("card text", "narration")                 -> numbered card
  ("example", "Label", "body\nlines", "narr") -> example box under the cards
"""

THEME = {
    "orientation": "portrait",          # 1080x1920, Reel-ready
    "colors": [(131, 58, 180), (225, 48, 108), (252, 176, 69)],
    "out": "instagram-for-business-guide.mp4",
}

TITLE = {
    "kicker": "STEP-BY-STEP GUIDE",
    "line1": "Instagram",
    "line2": "for Business",
    "sub": "Create your account, set it up for content creation & publish your first post",
    "narration": (
        "Welcome! In the next few minutes, you'll learn how to create an Instagram "
        "account for your business, set it up for content creation, and publish "
        "your first post. Let's go."
    ),
}

SLIDES = [
    {
        "title": "Create your account",
        "beats": [
            ("Download Instagram → tap Create new account",
             "Download the Instagram app from the App Store or Google Play, open it, and tap Create new account."),
            ("Sign up with a business email or phone",
             "Sign up with a business email or phone number, not your personal one, so your team can always get in."),
            ("Username = your brand name (short & easy to spell)",
             "Choose a username that matches your brand. Keep it short, easy to spell, and the same as your other social handles."),
            ("Profile photo: your logo, at least 320 × 320 px",
             "For your profile photo, upload your logo at least 320 by 320 pixels. It shows as a circle, so leave some space around the edges."),
        ],
    },
    {
        "title": "Switch to a Professional account",
        "beats": [
            ("Profile → Menu → Settings and privacy",
             "Next, go to your profile, tap the menu in the top corner, and open Settings and privacy."),
            ("Account type and tools → Switch to professional account",
             "Scroll to Account type and tools, then tap Switch to professional account."),
            ("Choose a category → select Business",
             "Pick the category that best describes you, like Bakery or Clothing store, and select Business."),
            ("Add contact info & connect your Facebook Page",
             "Add your contact details and, if you like, connect a Facebook Page. That unlocks ads and Meta Business Suite."),
            ("It's free: Insights, contact buttons, promotions",
             "It's completely free, and you get Insights, contact buttons, and the option to promote your posts."),
        ],
    },
    {
        "title": "Optimize your profile",
        "beats": [
            ("Name field: Brand + keyword (it's searchable)",
             "Your name field is searchable, so add a keyword that people search for."),
            ("Bio in 150 characters: What + Who + Call to action",
             "Write a bio in 150 characters: what you do, who it's for, and a clear call to action."),
            ("Add links (up to 5) & action buttons",
             "Add up to five links, like your website or menu, and turn on buttons such as Call, Email, or Book."),
            ("Story Highlights: Products · Reviews · FAQ",
             "Create Story Highlights like Products, Reviews, and FAQ, so new visitors find answers fast."),
            ("example", "Example profile",
             "Bloom Bakery | Custom Cakes\nCustom cakes for birthdays & weddings\nMumbai · Order 48 h ahead → tap Message\nbloombakery.in",
             "Here's an example. The brand name plus a keyword, a bio that says what and who, and a clear next step."),
        ],
    },
    {
        "title": "Plan your content",
        "beats": [
            ("Pick 3–4 content pillars",
             "Plan before you post. Choose three or four content pillars, the themes you'll come back to again and again."),
            ("Educate · Entertain · Inspire · Promote",
             "A simple mix is: educate, entertain, inspire, and promote."),
            ("80/20 rule: 80% value, 20% selling",
             "Follow the eighty twenty rule. Eighty percent value, twenty percent selling."),
            ("Brand kit: colors, fonts, templates",
             "Make a brand kit with your colors, fonts, and templates, so every post looks consistent. Free tools like Canva make this easy."),
        ],
    },
    {
        "title": "Know the formats & sizes",
        "beats": [
            ("Feed post: 1080 × 1350 px (4:5 portrait)",
             "For feed posts, use the portrait size: 1080 by 1350 pixels."),
            ("Carousel: up to 20 slides — great for tips",
             "Carousels hold up to twenty slides, and they're perfect for tips and tutorials."),
            ("Reels: 1080 × 1920 px (9:16) — hook in 3 seconds",
             "Reels are vertical, 1080 by 1920. They're the best way to reach new people, so hook viewers in the first three seconds."),
            ("Stories: 1080 × 1920 px — gone after 24 hours",
             "Stories use the same vertical size and disappear after twenty four hours. Use them for daily, behind the scenes moments."),
        ],
    },
    {
        "title": "Publish your post",
        "beats": [
            ("Tap  +  → choose Post, Reel or Story",
             "Now let's post. Tap the plus button and choose Post, Reel, or Story."),
            ("Select media → crop, edit, add music or text",
             "Select your photos or video, then crop, edit, and add music or text."),
            ("Write caption · tag people · add location",
             "Write your caption, tag people or products, and add your location so locals can find you."),
            ("Advanced settings → alt text or Schedule",
             "Under Advanced settings, you can add alt text for accessibility, or schedule the post for later."),
            ("Tap Share — you're live!",
             "Then tap Share. You're live!"),
        ],
    },
    {
        "title": "Write captions that convert",
        "beats": [
            ("Hook — the first line stops the scroll",
             "Great captions follow a simple formula. Start with a hook. The first line has to stop the scroll."),
            ("Value — a tip, a story or a benefit",
             "Then give value: a tip, a story, or a clear benefit."),
            ("Call to action — Save · Share · DM us",
             "End with a call to action, like save this post, share it with a friend, or send us a message."),
            ("example", "Example caption",
             "Stop ordering boring birthday cakes!\n3 easy ways to make yours unforgettable →\nSave this for your next party & DM us to order.\n#custombakes #birthdaycake #mumbaibakery",
             "Finish with three to five relevant hashtags. Quality beats quantity."),
        ],
    },
    {
        "title": "Stay consistent & engage",
        "beats": [
            ("Post 3–5× a week + Stories most days",
             "Consistency wins. Aim for three to five posts a week, plus Stories most days."),
            ("Reply to comments & DMs in the first hour",
             "Reply to comments and messages quickly, especially in the first hour after you post."),
            ("Spend 10 min a day engaging in your niche",
             "Spend ten minutes a day engaging with customers and accounts in your niche."),
            ("Team up: Collab posts with creators & brands",
             "Team up with other businesses and creators using Collab posts to reach new audiences."),
        ],
    },
    {
        "title": "Measure & improve",
        "beats": [
            ("Weekly: check Insights — reach, saves, shares, follows",
             "Every week, open Insights and check your reach, saves, shares, and new followers."),
            ("Find your best posting times & top formats",
             "See when your audience is online, and which formats perform best."),
            ("Double down on what works",
             "Then double down on what works, and drop what doesn't."),
            ("Plan a month ahead in Meta Business Suite",
             "Use Meta Business Suite on your computer to plan and schedule a whole month of content."),
        ],
    },
]

RECAP = {
    "title": "Your launch checklist",
    "items": [
        ("Create the account", "Let's recap. Create the account."),
        ("Switch to Professional → Business", "Switch to a professional business account."),
        ("Optimize name, bio, links", "Optimize your name, bio, and links."),
        ("Plan 3–4 content pillars", "Plan your content pillars."),
        ("Use the right sizes", "Use the right sizes."),
        ("Hook → Value → Call to action", "Write captions with a hook, value, and a call to action."),
        ("Post consistently & engage", "Post consistently and engage."),
        ("Review Insights weekly", "And review your Insights every week."),
    ],
}

OUTRO = {
    "line1": "Your first post is",
    "line2": "one tap away.",
    "sub": "Save this video & share it with your team",
    "narration": "Your first post is just one tap away. Save this video, share it with your team, and good luck!",
}

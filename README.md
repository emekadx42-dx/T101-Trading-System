# T101 Gold Bot — Telegram Automation Bot

## Files
- `bot.py` — the complete bot
- `requirements.txt` — Python dependencies
- `Procfile` — tells Railway how to run it

## Deployment Steps (Railway.app — Free)

### Step 1 — Create your bot on Telegram
1. Open Telegram, search @BotFather
2. Send `/newbot`
3. Name: **T101 Gold Bot**
4. Username: **t101goldbot** (or whatever is available)
5. Copy the token BotFather sends you — looks like `123456789:ABCdef...`

### Step 2 — Upload to GitHub
1. Go to github.com and create a free account if you don't have one
2. Create a new repository called `t101bot`
3. Upload all 4 files (bot.py, requirements.txt, Procfile, README.md)

### Step 3 — Deploy on Railway
1. Go to railway.app and sign up free
2. Click **New Project** → **Deploy from GitHub repo**
3. Select your `t101bot` repo
4. Click **Variables** and add:
   - Key: `BOT_TOKEN`
   - Value: paste your token from BotFather
5. Click **Deploy**

### Step 4 — Test it
1. Open Telegram
2. Search for your bot by its username
3. Send `/start`
4. You should see the welcome message with all the buttons

## That's it — the bot runs 24/7 for free.

## What the bot handles automatically:
- ✅ Welcome message with objection menu
- ✅ "Is this a scam?" → fires proof + MyFxBook link
- ✅ "Is $150 worth it?" → fires value script
- ✅ "What if I lose money?" → sets expectations correctly
- ✅ "I don't understand" → simple explanation of how it works
- ✅ "I don't have time" → reassures them setup is one afternoon
- ✅ Ready to join → fires payment link
- ✅ After payment → sends Telegram group link + onboarding
- ✅ Keyword detection — if they type anything, bot detects the topic and responds

## To update any message
Open bot.py and edit the message text between the triple quotes.
Push to GitHub and Railway redeploys automatically.

import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes
)

# ── CONFIG ────────────────────────────────────────────────────────────────────
BOT_TOKEN      = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")
SELAR_LINK     = "https://emmanuelpips.selar.com/t101autotrading"
TELEGRAM_GROUP = "https://telegram.me/+7yScGPr06Z80ODk0"
SUPPORT_WA     = "https://wa.me/2347012981932"
MYFXBOOK       = "https://www.myfxbook.com/portfolio/101-gold-bot-conservative/1197206"

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

# ── KEYBOARDS ─────────────────────────────────────────────────────────────────

def main_menu_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔒 Is this a scam?",                  callback_data="obj_scam")],
        [InlineKeyboardButton("💸 Is $150 worth it?",                callback_data="obj_price")],
        [InlineKeyboardButton("💰 How much do I need to start?",     callback_data="obj_deposit")],
        [InlineKeyboardButton("😰 What if I lose money?",            callback_data="obj_loss")],
        [InlineKeyboardButton("🤔 I don't understand how it works",  callback_data="obj_confused")],
        [InlineKeyboardButton("⏰ I don't have time to set it up",   callback_data="obj_time")],
        [InlineKeyboardButton("✅ I'm ready — show me how to join",  callback_data="ready")],
    ])

def back_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ I'm ready — join now", callback_data="ready")],
        [InlineKeyboardButton("🔙 See other questions",  callback_data="menu")],
    ])

def proof_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📊 See MyFxBook Verification", url=MYFXBOOK)],
        [InlineKeyboardButton("✅ I'm ready — join now",       callback_data="ready")],
        [InlineKeyboardButton("🔙 See other questions",        callback_data="menu")],
    ])

def ready_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💳 Join T101 — $150",      url=SELAR_LINK)],
        [InlineKeyboardButton("💬 Talk to support first", url=SUPPORT_WA)],
    ])

def after_payment_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📲 Join the T101 Community", url=TELEGRAM_GROUP)],
        [InlineKeyboardButton("💬 Setup help (WhatsApp)",   url=SUPPORT_WA)],
    ])

# ── MESSAGES ──────────────────────────────────────────────────────────────────

WELCOME_MSG = """👋 Welcome to *T101 — Automated Gold Trading*

I'm the T101 bot. I'll answer every question and help you decide if this is right for you.

Here's the short version:

🤖 *Your own gold trading bot* — runs automatically on your MT5 account, 24/5
🔒 *Your money stays in your account* — nobody else has access, ever
📊 *Verified results* — tracked publicly on MyFxBook, nothing hidden

👇 What's your biggest concern right now?"""

SCAM_MSG = """🔒 *"Is this a scam?"*

I understand why you're asking. The forex space in Africa is full of scammers and I don't blame you for being careful.

Here's what makes T101 different:

✅ *Your money never leaves your account* — you fund your own broker. We never ask you to send us money to trade for you.

✅ *Verified on MyFxBook* — our bot performance is publicly tracked. Every trade, every win, every loss. Nothing hidden.

✅ *You receive the actual bot file* — a real .ex5 file that installs directly on your MT5. Not a promise. A file.

✅ *370%+ verified gain* — not a screenshot. A live public record anyone can check right now.

✅ *Members across Africa* — Nigeria, Ghana, Kenya, South Africa, Botswana. Real people running this every day.

The difference between T101 and a scam: a scammer takes your money and disappears. We send you a bot file, walk you through setup, and support you after. We never touch a single kobo of your money."""

PRICE_MSG = """💸 *"Is $150 worth it?"*

Let me put it this way.

$150 gets you:

✅ The T101 gold trading bot file (.ex5) — yours to keep forever
✅ Full installation guide — step by step, nothing left out
✅ If you can't install it — our team does it with you personally
✅ Lifetime access to the T101 community on Telegram
✅ Every new bot we verify is shared with you automatically, forever
✅ Active traders across Africa sharing live results daily

*One profitable week can return $150 many times over.*

Members who start with $200–$500 have reported returns that paid back the membership fee within the first few weeks.

This is a *one-time fee.* No subscription. No monthly charges. Pay once, use forever.

The real question is not "is $150 worth it?" — it's *what does one more month without this cost you?*"""

DEPOSIT_MSG = """💰 *"How much do I need to start?"*

Great question — here's the honest answer:

💵 *Minimum: $200*
This is the least we recommend to run the bot properly. The bot can trade at this level and still produce meaningful results.

💵 *Ideal: $500 – $1,000*
The more capital you start with, the better the bot performs — position sizes are larger and profits compound faster.

💵 *$1,000 and above*
This is where members start to see serious returns. Several of our members started here and have not looked back.

⚠️ *Important:*
Only trade with money you can afford to leave in the account. Do not use rent money or emergency funds. Give the bot at least 30–60 days to show its full performance.

The $150 membership fee is separate from your trading capital. Your trading capital goes into your Deriv broker account — it stays there, under your full control, at all times."""

LOSS_MSG = """😰 *"What if I lose money?"*

This is the most important question you can ask — and I respect you for asking it.

Here's the honest truth:

⚠️ *This is trading. The bot has losing trades.*

Gold moves. Sometimes in your favour, sometimes against you. Every profitable trading system in the world has losing trades. That is not a problem. That is how trading works.

What matters is *overall performance over time.*

📊 Our bot is up *370%+* on a verified live account tracked publicly on MyFxBook. That number includes every single losing trade.

*What kills people is not the losses — it's panicking during a drawdown and switching the bot off.*

A losing day is normal. A losing week can happen. Members who stay calm and let the system run are the ones who see real results.

We make sure you understand this fully before you join. We want members who trust the system — not members who panic at the first red trade."""

CONFUSED_MSG = """🤔 *"I don't understand how it works"*

No problem — here's the simple version.

Gold (XAUUSD) is the most traded commodity in the world. Its price moves up and down every day.

A trading bot watches the gold price 24 hours a day and automatically buys or sells based on tested rules — rules verified to be profitable over time.

*Here's what happens when you join T101:*

1️⃣ You open a Deriv broker account — free, takes 10 minutes
2️⃣ You fund it with your starting capital ($200 minimum)
3️⃣ You receive the T101 bot file (.ex5) — delivered instantly after payment
4️⃣ You install it on MT5 following our step-by-step guide
5️⃣ If you get stuck — our team installs it with you on WhatsApp
6️⃣ The bot starts trading automatically
7️⃣ You check results when you want — that's it

*You don't need to know anything about forex.*
No charts. No decisions. No monitoring. The bot handles everything."""

TIME_MSG = """⏰ *"I don't have time to set it up"*

This is exactly why T101 was built — for busy people.

*The whole point is that you don't trade. The bot trades for you.*

Setup takes *one afternoon.* After that — nothing. The bot runs while you work, sleep, eat, and live your life.

Here's what setup actually looks like:

1️⃣ Open Deriv account — 10 minutes
2️⃣ Receive your bot file — delivered instantly after payment
3️⃣ Follow our installation guide — 20 to 30 minutes
4️⃣ Stuck? Our team gets on WhatsApp with you and does it together

After setup you spend maybe 5 minutes a day glancing at results. That's it.

Our busiest members — doctors, civil servants, business owners — benefit the most because they have zero time to trade manually. The bot does it all."""

READY_MSG = """✅ *You're ready to join T101!*

Here's what happens the moment you pay:

1️⃣ Complete payment — $150 one-time, no subscription
2️⃣ Your welcome package is delivered automatically — it contains your bot file and full setup guide
3️⃣ Join the private T101 Telegram community
4️⃣ Follow the setup steps
5️⃣ Bot is live — same day

*Any questions during setup?* Our support team is on WhatsApp Monday to Saturday, 8am–8pm WAT.

👇 Ready to go?"""

# ── HANDLERS ──────────────────────────────────────────────────────────────────

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME_MSG, parse_mode="Markdown", reply_markup=main_menu_kb()
    )

async def button(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    d = q.data

    if d == "menu":
        await q.edit_message_text(WELCOME_MSG, parse_mode="Markdown", reply_markup=main_menu_kb())
    elif d == "obj_scam":
        await q.edit_message_text(SCAM_MSG, parse_mode="Markdown", reply_markup=proof_kb())
    elif d == "obj_price":
        await q.edit_message_text(PRICE_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif d == "obj_deposit":
        await q.edit_message_text(DEPOSIT_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif d == "obj_loss":
        await q.edit_message_text(LOSS_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif d == "obj_confused":
        await q.edit_message_text(CONFUSED_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif d == "obj_time":
        await q.edit_message_text(TIME_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif d == "ready":
        await q.edit_message_text(READY_MSG, parse_mode="Markdown", reply_markup=ready_kb())

async def fallback(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    txt = (update.message.text or "").lower()

    if any(w in txt for w in ["scam", "real", "legit", "fake", "trust"]):
        await update.message.reply_text(SCAM_MSG, parse_mode="Markdown", reply_markup=proof_kb())
    elif any(w in txt for w in ["price", "150", "cost", "worth", "expensive"]):
        await update.message.reply_text(PRICE_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif any(w in txt for w in ["deposit", "minimum", "capital", "how much", "start with", "200", "1000"]):
        await update.message.reply_text(DEPOSIT_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif any(w in txt for w in ["lose", "loss", "risk", "drawdown", "safe"]):
        await update.message.reply_text(LOSS_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif any(w in txt for w in ["how", "work", "understand", "explain", "what is"]):
        await update.message.reply_text(CONFUSED_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif any(w in txt for w in ["time", "busy", "setup", "difficult", "hard", "complicated"]):
        await update.message.reply_text(TIME_MSG, parse_mode="Markdown", reply_markup=back_kb())
    elif any(w in txt for w in ["join", "ready", "pay", "buy", "want"]):
        await update.message.reply_text(READY_MSG, parse_mode="Markdown", reply_markup=ready_kb())
    else:
        await update.message.reply_text(
            "👇 Tap one of the options below and I'll answer right away:",
            reply_markup=main_menu_kb()
        )

# ── MAIN ──────────────────────────────────────────────────────────────────────

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, fallback))
    log.info("T101 bot is running...")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()

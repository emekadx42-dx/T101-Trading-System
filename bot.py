import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes
)

# ── CONFIG ──────────────────────────────────────────────────────────────────
BOT_TOKEN = os.environ.get("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

SELAR_LINK     = "https://emmanuelpips.selar.com/t101autotrading"
TELEGRAM_GROUP = "https://telegram.me/+7yScGPr06Z80ODk0"
SUPPORT_WA     = "https://wa.me/2347012981932"
MYFXBOOK       = "https://www.myfxbook.com/portfolio/101-gold-bot-conservative/1197206"

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

# ── KEYBOARDS ────────────────────────────────────────────────────────────────

def main_menu_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔒 Is this a scam?",              callback_data="obj_scam")],
        [InlineKeyboardButton("💸 Is $150 worth it?",            callback_data="obj_price")],
        [InlineKeyboardButton("😰 What if I lose money?",        callback_data="obj_loss")],
        [InlineKeyboardButton("🤔 I don't understand how it works", callback_data="obj_confused")],
        [InlineKeyboardButton("⏰ I don't have time to set it up", callback_data="obj_time")],
        [InlineKeyboardButton("✅ I'm ready — show me how to join", callback_data="ready")],
    ])

def back_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ I'm ready — join now", callback_data="ready")],
        [InlineKeyboardButton("🔙 See other questions",  callback_data="menu")],
    ])

def proof_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📊 See MyFxBook Verification", url=MYFXBOOK)],
        [InlineKeyboardButton("✅ I'm ready — join now", callback_data="ready")],
        [InlineKeyboardButton("🔙 See other questions",  callback_data="menu")],
    ])

def ready_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💳 Join T101 — $150",     url=SELAR_LINK)],
        [InlineKeyboardButton("💬 Talk to support first", url=SUPPORT_WA)],
    ])

def welcome_kb():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📲 Join the T101 Community", url=TELEGRAM_GROUP)],
        [InlineKeyboardButton("💬 Setup help (WhatsApp)",   url=SUPPORT_WA)],
    ])

# ── MESSAGES ─────────────────────────────────────────────────────────────────

WELCOME_MSG = """👋 Welcome to *T101 — Automated Gold Trading*

I'm the T101 bot. I'll answer your questions and help you decide if this is right for you.

Here's the short version of what T101 is:

🤖 *Your own gold trading bot* — running automatically on your MT5 account, 24 hours a day, 5 days a week.

🔒 *Your money stays in your account* — nobody else has access. No investor password. No account manager.

📊 *Verified results* — our performance is publicly tracked on MyFxBook. No fake screenshots.

👇 What's your biggest concern right now?"""

SCAM_MSG = """🔒 *"Is this a scam?"*

I understand why you're asking. The forex space in Africa is full of scammers and I don't blame you for being careful.

Here's what makes T101 different:

✅ *Your money never leaves your account* — you fund your own broker account. We never ask you to send us money to "trade for you."

✅ *Verified on MyFxBook* — our bot performance is publicly tracked. You can see every trade, every win, every loss. Nothing is hidden.

✅ *You own the bot licence* — you buy directly from MQL5. Nobody can take it from you.

✅ *370%+ verified gain* — not a screenshot. A live, public record anyone can check.

✅ *200+ members across Africa* — Nigeria, Ghana, Kenya, South Africa, Botswana. Real people running this every day.

The difference between T101 and a scam: a scammer takes your money. We teach you to run a bot on YOUR account with YOUR money. We never touch a single kobo."""

PRICE_MSG = """💸 *"Is $150 worth it?"*

Let me put it this way.

$150 buys you:

✅ A gold trading bot running 24/5 on your own account
✅ Full setup training — video walkthrough from scratch
✅ Lifetime access — every new bot we find is yours forever
✅ Active community — traders across Africa sharing live results daily
✅ Personal setup support — if you can't connect it, we do it with you

*One profitable trading day can return $150 many times over.*

Our members who started with $200-$500 capital have reported consistent monthly returns that paid back the membership fee in the first few weeks.

This is not a monthly subscription. It is a one-time fee for lifetime access.

The real question is not "is $150 worth it?"

The real question is: *what does one more month of not having this cost you?*"""

LOSS_MSG = """😰 *"What if I lose money?"*

This is the most important question you can ask — and I respect you for asking it.

Here's the honest truth:

⚠️ *This is trading. The bot has losing trades.*

Gold moves. Sometimes in your favour, sometimes against you. Every trading system in the world — including the most profitable ones — has losing trades. That is not a problem. That is how trading works.

What matters is the *overall performance over time.*

📊 Our bot is up *370%+* on a verified live account tracked publicly on MyFxBook. That number includes every single losing trade.

*What kills people is not the losses — it's panicking during a drawdown and switching off the bot.*

A losing day is normal. A losing week can happen. Members who stay calm and let the system run are the ones who see results.

Before you join we make sure you understand this fully. We don't want members who will panic. We want members who understand trading and trust the system."""

CONFUSED_MSG = """🤔 *"I don't understand how it works"*

No problem — let me explain it simply.

*Gold (XAUUSD) is the most traded commodity in the world.* Its price moves up and down every day based on global events.

A trading bot is a computer program that watches the gold price 24 hours a day and automatically buys or sells based on rules — rules that have been tested and verified to be profitable over time.

*Here's what happens when you join T101:*

1️⃣ You open a broker account (we recommend Deriv — free to open)
2️⃣ You fund it with whatever amount you're comfortable with
3️⃣ You install the bot on your MT5 app — we walk you through every step
4️⃣ The bot starts trading automatically
5️⃣ You check your account when you want — that's it

*You don't need to know anything about forex.*

You don't need to watch charts. You don't need to make any trading decisions. The bot does everything.

Most members are fully set up and live within the same day they join."""

TIME_MSG = """⏰ *"I don't have time to set it up"*

This is exactly why T101 was built.

*The whole point is that you don't trade. The bot trades for you.*

Setup takes *one afternoon.* After that — nothing. The bot runs while you work, sleep, eat, and live your life.

Here is what setup looks like:

1️⃣ Open Deriv account — 10 minutes
2️⃣ Watch our setup video — 20 minutes
3️⃣ Install the bot following our step-by-step guide — 30 minutes
4️⃣ Done — bot is live

*And if any of that feels too technical?* Our support team will do it WITH you on a WhatsApp call. You don't figure anything out alone.

After setup you spend maybe 5 minutes a day checking results. That's it.

The busiest members — doctors, business owners, civil servants — are the ones who benefit most because they genuinely have no time to trade manually."""

READY_MSG = """✅ *You're ready to join T101!*

Here's what happens next:

1️⃣ Click the button below to pay — *$150 one-time, no subscription*
2️⃣ You'll receive your welcome package immediately after payment
3️⃣ Join the private Telegram community
4️⃣ Watch the setup video and follow the steps
5️⃣ Your bot is live — same day

*Any questions during setup?* Our support team is on WhatsApp, Monday to Saturday, 8am–8pm WAT.

👇 Ready to go?"""

POST_PAYMENT_MSG = """🎉 *Welcome to T101!*

You've just made one of the smartest decisions of your trading life.

Here's what to do RIGHT NOW:

*Step 1* — Join the private T101 community 👇
*Step 2* — Inside the group, find the pinned messages — your setup guide is there
*Step 3* — Watch the full setup video before doing anything else
*Step 4* — Follow the steps to connect your bot to your Deriv account
*Step 5* — Message support if you need any help

⚠️ *Important before you start:*
The bot trades gold. Gold moves — sometimes it wins, sometimes it loses. *A losing trade is completely normal.* Do not panic. Do not switch off the bot during a drawdown. Give the system time to work.

Members who follow this rule are the ones who see real results. 💪

Welcome to the future of trading in Africa. 🌍"""

# ── HANDLERS ─────────────────────────────────────────────────────────────────

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME_MSG, parse_mode="Markdown", reply_markup=main_menu_kb()
    )

async def button(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    d = q.data

    if d == "menu":
        await q.edit_message_text(
            WELCOME_MSG, parse_mode="Markdown", reply_markup=main_menu_kb()
        )
    elif d == "obj_scam":
        await q.edit_message_text(
            SCAM_MSG, parse_mode="Markdown", reply_markup=proof_kb()
        )
    elif d == "obj_price":
        await q.edit_message_text(
            PRICE_MSG, parse_mode="Markdown", reply_markup=back_kb()
        )
    elif d == "obj_loss":
        await q.edit_message_text(
            LOSS_MSG, parse_mode="Markdown", reply_markup=back_kb()
        )
    elif d == "obj_confused":
        await q.edit_message_text(
            CONFUSED_MSG, parse_mode="Markdown", reply_markup=back_kb()
        )
    elif d == "obj_time":
        await q.edit_message_text(
            TIME_MSG, parse_mode="Markdown", reply_markup=back_kb()
        )
    elif d == "ready":
        await q.edit_message_text(
            READY_MSG, parse_mode="Markdown", reply_markup=ready_kb()
        )
    elif d == "paid":
        await q.edit_message_text(
            POST_PAYMENT_MSG, parse_mode="Markdown", reply_markup=welcome_kb()
        )

async def fallback(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    """Catch any free-text message and bring them back to the menu."""
    txt = (update.message.text or "").lower()

    # Keyword shortcuts
    if any(w in txt for w in ["scam", "real", "legit", "fake", "trust"]):
        await update.message.reply_text(
            SCAM_MSG, parse_mode="Markdown", reply_markup=proof_kb()
        )
    elif any(w in txt for w in ["price", "150", "cost", "worth", "expensive", "cheap"]):
        await update.message.reply_text(
            PRICE_MSG, parse_mode="Markdown", reply_markup=back_kb()
        )
    elif any(w in txt for w in ["lose", "loss", "risk", "drawdown", "safe"]):
        await update.message.reply_text(
            LOSS_MSG, parse_mode="Markdown", reply_markup=back_kb()
        )
    elif any(w in txt for w in ["how", "work", "understand", "explain", "what is"]):
        await update.message.reply_text(
            CONFUSED_MSG, parse_mode="Markdown", reply_markup=back_kb()
        )
    elif any(w in txt for w in ["time", "busy", "setup", "difficult", "hard", "complicated"]):
        await update.message.reply_text(
            TIME_MSG, parse_mode="Markdown", reply_markup=back_kb()
        )
    elif any(w in txt for w in ["join", "ready", "pay", "buy", "want"]):
        await update.message.reply_text(
            READY_MSG, parse_mode="Markdown", reply_markup=ready_kb()
        )
    elif any(w in txt for w in ["paid", "payment", "done", "joined"]):
        await update.message.reply_text(
            POST_PAYMENT_MSG, parse_mode="Markdown", reply_markup=welcome_kb()
        )
    else:
        await update.message.reply_text(
            "👇 Tap one of the options below and I'll answer right away:",
            reply_markup=main_menu_kb()
        )

# ── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, fallback))
    log.info("T101 bot is running...")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()

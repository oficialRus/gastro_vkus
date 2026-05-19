import asyncio
import logging

from maxapi import Bot, Dispatcher
from maxapi.types import BotStarted, CommandStart, LinkButton, MessageCreated
from maxapi.utils.inline_keyboard import InlineKeyboardBuilder

import config
from storage import is_new_user, mark_user_seen

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

bot = Bot(config.MAX_BOT_TOKEN)
dp = Dispatcher()


def _welcome_keyboard() -> InlineKeyboardBuilder:
    builder = InlineKeyboardBuilder()
    builder.row(
        LinkButton(text="Подписаться на канал", url=config.CHANNEL_URL),
    )
    builder.row(
        LinkButton(text="Контакты, связаться", url=config.CONTACTS_URL),
    )
    return builder


async def send_welcome_if_first(user_id: int, chat_id: int) -> bool:
    if not is_new_user(user_id):
        return False

    await bot.send_message(
        chat_id=chat_id,
        text=config.WELCOME_TEXT,
        attachments=[_welcome_keyboard().as_markup()],
    )
    mark_user_seen(user_id)
    return True


@dp.bot_started()
async def on_bot_started(event: BotStarted) -> None:
    user_id = event.user.user_id
    await send_welcome_if_first(user_id, event.chat_id)


@dp.message_created(CommandStart())
async def on_start_command(event: MessageCreated) -> None:
    user_id = event.message.sender.user_id
    chat_id = event.message.recipient.chat_id
    await send_welcome_if_first(user_id, chat_id)


async def main() -> None:
    logging.info("Бот запущен (long polling). Остановка: Ctrl+C")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

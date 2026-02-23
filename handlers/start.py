from aiogram.filters import CommandStart
from aiogram import Router
from aiogram.types import Message

router=Router()

@router.message(CommandStart())
async def start_handler(msg:Message)
   await msg.answer(f"Assalomu Aleykum {msg.from_user.full_name},botga xush kelibsiz")
from aiogram.fsm.state import State, StatesGroup


class NameGame(StatesGroup):
    title = State()
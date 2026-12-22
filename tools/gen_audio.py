# -*- coding: utf-8 -*-
"""Бесплатная озвучка вступления лонгрида (edge-tts, голос ru-RU-SvetlanaNeural)."""
import asyncio
from pathlib import Path

import edge_tts

TEXT = (
    "Привет! Это аудиоверсия вступления лонгрида «Интернет после хайпа: "
    "Веб три ноль, метавселенные и образование». К две тысячи двадцать шестому году "
    "интернетом пользуются шесть целых три десятых миллиарда человек — семьдесят шесть "
    "процентов населения планеты. Но два миллиарда всё ещё офлайн. В этом лонгриде мы "
    "разберём, что осталось от метавселенных после коррекции ожиданий, как устроен "
    "технологический стек Веб три ноль, и какие интернет-технологии действительно "
    "меняют школы и университеты. Приятного чтения!"
)

async def main():
    out = Path(__file__).resolve().parent.parent / "assets" / "intro.mp3"
    out.parent.mkdir(exist_ok=True)
    await edge_tts.Communicate(TEXT, voice="ru-RU-SvetlanaNeural").save(str(out))
    print("saved:", out)

asyncio.run(main())

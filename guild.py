import asyncio


async def getBasic(guild):
    mbCh = None
    vcbCh = None
    acbCh = None
    tcbCh = None
    momoCh = None
    for category in guild.categories:
        if "banking transactions" in category.name.lower():
            for channel in category.channels:
                if "mb" == channel.name:
                    mbCh = channel
                elif "tcb" == channel.name:
                    tcbCh = channel
                elif "acb" == channel.name:
                    acbCh = channel
                elif "vcb" == channel.name:
                    vcbCh = channel
                elif "momo" == channel.name:
                    momoCh = channel
    return {
        "mbCh": mbCh,
        "acbCh": acbCh,
        "tcbCh": tcbCh,
        "vcbCh": vcbCh,
        "momoCh": momoCh,
    }

from app.prisma.client import prisma

async def connect_db():
    await prisma.connect()

async def disconnect_db():
    await prisma.disconnect()

import asyncio
from sqlalchemy import text
from app.database.db import Session



SQL = """
CREATE TABLE clients (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    surname VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL UNIQUE,
    email VARCHAR(255) UNIQUE,
    date_of_birth DATE NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE subscriptions (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    client_id INTEGER NOT NULL,
    
    FOREIGN KEY (client_id)
        REFERENCES clients(id),

    start_date DATE NOT NULL,
    end_date DATE NOT NULL,

    purchase_price DECIMAL(10,2) NOT NULL
);

CREATE TABLE visits (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    subscription_id INTEGER NOT NULL,
    
    FOREIGN KEY (subscription_id)
        REFERENCES subscriptions(id),

    visited_at TIMESTAMPTZ NOT NULL
);

"""


statements = [
    statement.strip()
    for statement in SQL.split(";")
    if statement.strip()
]

async def init_db():
    async with Session() as session:
        for statement in statements:
            await session.execute(
                text(statement)
            )

        await session.commit()






if __name__ == "__main__":
    asyncio.run(init_db())
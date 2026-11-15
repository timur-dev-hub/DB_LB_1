import asyncio
import sys

from sqlalchemy import text

from app.database.db import Session, engine, Base
from app.database.models.clients import Client
from app.database.models.subscriptions import Subscription
from app.database.models.visits import Visit


init_SQL = """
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

add_SQL= """


INSERT INTO clients (name, surname, phone, email, date_of_birth)
VALUES
    ('Іван', 'Петренко', '+380501234567', 'ivan@gmail.com', '2000-05-15'),
    ('Олена', 'Коваленко', '+380501234568', 'olena@gmail.com', '1999-03-20'),
    ('Андрій', 'Шевченко', '+380501234569', 'andrii@gmail.com', '2001-07-10'),
    ('Марія', 'Бондаренко', '+380501234570', 'maria@gmail.com', '2002-11-25'),
    ('Олександр', 'Ткаченко', '+380501234571', NULL, '1998-01-12');
    
INSERT INTO subscriptions (client_id, start_date, end_date, purchase_price)
VALUES
    (1, '10.10.2026', '10.11.2026', '1000.0'),
    (2, '05.10.2026', '05.12.2026', '1800.0'),
    (3, '01.06.2026', '01.12.2026', '2500.0'),
    (4, '01.01.2026', '01.01.2027', '4000.0'),
    (5, '02.11.2026', '02.12.2026', '1000.0');

INSERT INTO visits (subscription_id, visited_at)
VALUES
    (1, '2026-11-04 12:30:00'),
    (2, '2026-10-06 11:21:40'),
    (3, '2026-06-02 18:10:32'),
    (4, '2026-01-03 12:58:11'),
    (5, '2026-11-04 15:15:10');
    
"""



async def drop_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)




async def init_db():
    await drop_db()

    statements = [
        statement.strip()
        for statement in init_SQL.split(";")
        if statement.strip()
    ]

    async with Session() as session:
        for statement in statements:
            await session.execute(
                text(statement)
            )

        await session.commit()

async def add_test_entries():
    statements = [
        statement.strip()
        for statement in add_SQL.split(";")
        if statement.strip()
    ]
    async with Session() as session:
        for statement in statements:
            await session.execute(
                text(statement)
            )

        await session.commit()




if __name__ == "__main__":
    if sys.argv[1] == "--init":
        asyncio.run(init_db())
    elif sys.argv[1] == "--drop":
        asyncio.run(drop_db())
    elif sys.argv[1] == "--test-entries":
        asyncio.run(add_test_entries())
    elif sys.argv[1] == "--help" or sys.argv[1] == "-h":
        print("--init            create tables\n"
              "--drop            delete tables\n"
              "--test-entries    add test entries\n"
              "-h --help         show help")
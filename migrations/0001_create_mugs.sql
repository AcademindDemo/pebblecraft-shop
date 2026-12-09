CREATE TABLE mugs (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    material TEXT NOT NULL,
    capacity_ml INTEGER NOT NULL,
    price_cents INTEGER NOT NULL
);

INSERT INTO mugs (id, name, material, capacity_ml, price_cents) VALUES
    (1, 'Riverstone Mug', 'stoneware', 350, 2499),
    (2, 'Fern Mug', 'stoneware', 300, 2800),
    (3, 'Tidepool Mug', 'porcelain', 320, 3200),
    (4, 'Ember Espresso Cup', 'porcelain', 90, 1650),
    (5, 'Oat Latte Mug', 'stoneware', 450, 2950),
    (6, 'Pebble Travel Tumbler', 'stoneware', 400, 3400);

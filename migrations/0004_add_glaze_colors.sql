ALTER TABLE mugs ADD COLUMN glaze TEXT NOT NULL DEFAULT 'natural';

UPDATE mugs SET glaze = 'slate grey' WHERE id = 1;
UPDATE mugs SET glaze = 'moss green' WHERE id = 2;
UPDATE mugs SET glaze = 'sea blue' WHERE id = 3;
UPDATE mugs SET glaze = 'rust' WHERE id = 4;
UPDATE mugs SET glaze = 'oat' WHERE id = 5;
UPDATE mugs SET glaze = 'charcoal' WHERE id = 6;

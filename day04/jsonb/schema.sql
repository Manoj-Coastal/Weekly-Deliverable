CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price NUMERIC NOT NULL,
    metadata JSONB
);

INSERT INTO products (name, price, metadata) VALUES
(
  'Laptop',
  75000,
  '{"brand":"Dell","ram":"16GB","ssd":"512GB","processor":"i7"}'
),
(
  'Smartphone',
  30000,
  '{"brand":"Samsung","camera":"108MP","battery":"5000mAh"}'
);

SELECT name, metadata FROM products;

SELECT
    name,
    metadata->>'brand' AS brand
FROM products;

SELECT *
FROM products
WHERE metadata->>'brand' = 'Dell';

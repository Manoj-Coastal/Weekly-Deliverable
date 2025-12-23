CREATE TABLE categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    parent_id INT REFERENCES categories(id)
);

INSERT INTO categories (name, parent_id) VALUES
('Electronics', NULL),
('Mobiles', 1),
('Android', 2),
('iOS', 2),
('Laptops', 1),
('Gaming', 5),
('Business', 5);


WITH RECURSIVE category_tree AS (

    -- Base Query: Fetch root categories
    SELECT
        id,
        name,
        parent_id,
        1 AS level
    FROM categories
    WHERE parent_id IS NULL

    UNION ALL

    -- Recursive Query: Fetch child categories
    SELECT
        c.id,
        c.name,
        c.parent_id,
        ct.level + 1
    FROM categories c
    INNER JOIN category_tree ct
        ON c.parent_id = ct.id
)

SELECT * FROM category_tree;

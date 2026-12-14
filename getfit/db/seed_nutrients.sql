-- GetFit nutrient catalog seed
-- PostgreSQL
--
-- Assumptions:
--   1. The nutrients table has: id, key, name, unit, category, basis_unit.
--   2. The nutrients table is empty when this script is first run.
--   3. Nutrient amounts entered in GetFit are measured per food serving.
--
-- Add the key column with an Alembic migration before running this script:
--   key VARCHAR(100) NOT NULL UNIQUE
--
-- Explicit IDs are used so they match the IDs in the accompanying
-- TypeScript catalog. Do not change these IDs independently in either place.

INSERT INTO nutrients (id, key, name, unit, category, basis_unit)
VALUES
    (1,  'saturated_fat',       'Saturated Fat',       'g',   'fats',          'per serving'),
    (2,  'trans_fat',           'Trans Fat',           'g',   'fats',          'per serving'),
    (3,  'monounsaturated_fat', 'Monounsaturated Fat', 'g',   'fats',          'per serving'),
    (4,  'polyunsaturated_fat', 'Polyunsaturated Fat', 'g',   'fats',          'per serving'),

    (5,  'dietary_fiber',       'Dietary Fiber',       'g',   'carbohydrates', 'per serving'),
    (6,  'total_sugars',        'Total Sugars',        'g',   'carbohydrates', 'per serving'),
    (7,  'added_sugars',        'Added Sugars',        'g',   'carbohydrates', 'per serving'),

    (8,  'vitamin_a',           'Vitamin A',           'mcg', 'vitamins',      'per serving'),
    (9,  'vitamin_c',           'Vitamin C',           'mg',  'vitamins',      'per serving'),
    (10, 'vitamin_d',           'Vitamin D',           'mcg', 'vitamins',      'per serving'),
    (11, 'vitamin_e',           'Vitamin E',           'mg',  'vitamins',      'per serving'),
    (12, 'vitamin_k',           'Vitamin K',           'mcg', 'vitamins',      'per serving'),
    (13, 'vitamin_b6',          'Vitamin B6',          'mg',  'vitamins',      'per serving'),
    (14, 'vitamin_b12',         'Vitamin B12',         'mcg', 'vitamins',      'per serving'),
    (15, 'folate',              'Folate',              'mcg', 'vitamins',      'per serving'),
    (16, 'thiamin',             'Thiamin (B1)',        'mg',  'vitamins',      'per serving'),
    (17, 'riboflavin',          'Riboflavin (B2)',     'mg',  'vitamins',      'per serving'),
    (18, 'niacin',              'Niacin (B3)',         'mg',  'vitamins',      'per serving'),

    (19, 'calcium',             'Calcium',             'mg',  'minerals',      'per serving'),
    (20, 'iron',                'Iron',                'mg',  'minerals',      'per serving'),
    (21, 'potassium',           'Potassium',           'mg',  'minerals',      'per serving'),
    (22, 'sodium',              'Sodium',              'mg',  'minerals',      'per serving'),
    (23, 'magnesium',           'Magnesium',           'mg',  'minerals',      'per serving'),
    (24, 'zinc',                'Zinc',                'mg',  'minerals',      'per serving'),
    (25, 'phosphorus',          'Phosphorus',          'mg',  'minerals',      'per serving'),

    (26, 'cholesterol',         'Cholesterol',         'mg',  'other',         'per serving'),
    (27, 'caffeine',            'Caffeine',            'mg',  'other',         'per serving');

-- Keep the PostgreSQL auto-increment sequence above the explicitly inserted IDs.
SELECT setval(
    pg_get_serial_sequence('nutrients', 'id'),
    (SELECT MAX(id) FROM nutrients)
);
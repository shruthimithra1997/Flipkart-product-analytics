CREATE DATABASE IF NOT EXISTS flipkart_db;
use flipkart_db;
CREATE TABLE flipkart_other_products (
product_id INT PRIMARY KEY,
product_name VARCHAR(255),
category VARCHAR(100),
sub_category VARCHAR(100),
brand VARCHAR(100),
retail_price FLOAT,
discount_price FLOAT,
discount_percentage FLOAT,
discount_amount FLOAT,
price_difference FLOAT,
rating FLOAT,
num_reviews INT,
seller_name VARCHAR(150),
stock_status VARCHAR(50),
rating_category VARCHAR(50)
);
show tables;


select count(*) from flipkart_other_products;
use flipkart_db;

create table category_catalog(
product_id int primary key,
product_name varchar(255),
brand varchar(100),
retail_price float,
discount_price FLOAT,
discount_percentage FLOAT,
discount_amount FLOAT,
rating FLOAT,
review_count int,
product_url text,
main_category varchar(100),
sub_category varchar(100));

select count(*) from category_catalog;

describe category_catalog;

use flipkart_db;

create table seller_performance(
product_id int primary key,
product_name varchar(500),
rating float,
review_count int,
stock_status varchar(100),
rating_category varchar(50),
seller_name varchar(255));

describe seller_performance;

select count(*) from seller_performance;

-- QUESTION 1
-- Total product listings and average customer rating

SELECT
COUNT(*) AS total_product_listings,
AVG(rating) AS average_customer_rating
FROM flipkart_other_products;


-- QUESTION 2
-- Minimum, maximum and average retail price

SELECT
MIN(retail_price) AS minimum_retail_price,
MAX(retail_price) AS maximum_retail_price,
AVG(retail_price) AS average_retail_price
FROM flipkart_other_products;


-- QUESTION 3
-- Minimum, maximum and average discount percentage

SELECT
MIN(discount_percentage) AS minimum_discount,
MAX(discount_percentage) AS maximum_discount,
AVG(discount_percentage) AS average_discount
FROM flipkart_other_products;


-- QUESTION 4
-- Products with discount percentage greater than 30%

SELECT
product_id,
product_name,
brand,
retail_price,
discount_price,
discount_percentage
FROM flipkart_other_products
WHERE discount_percentage > 30;


-- QUESTION 5
-- Products with customer rating of 4.0 or higher

SELECT
product_id,
product_name,
brand,
rating,
num_reviews
FROM flipkart_other_products
WHERE rating >= 4.0;


-- QUESTION 6
-- Number of products in each category and subcategory

SELECT
category,
sub_category,
COUNT(*) AS total_products
FROM flipkart_other_products
GROUP BY category, sub_category
ORDER BY total_products DESC;


-- QUESTION 7
-- Average discount percentage for each category

SELECT
category,
AVG(discount_percentage) AS average_discount_percentage
FROM flipkart_other_products
GROUP BY category
ORDER BY average_discount_percentage DESC;


-- QUESTION 8
-- Categories having more than 100 product listings

SELECT
category,
COUNT(*) AS total_products
FROM flipkart_other_products
GROUP BY category
HAVING COUNT(*) > 100
ORDER BY total_products DESC;


-- QUESTION 9
-- Brands having more than 10 product listings

SELECT
brand,
COUNT(*) AS total_products
FROM flipkart_other_products
GROUP BY brand
HAVING COUNT(*) > 10
ORDER BY total_products DESC;


-- QUESTION 10
-- Top 10 products with highest discount percentage

SELECT
product_id,
product_name,
brand,
retail_price,
discount_price,
discount_percentage
FROM flipkart_other_products
ORDER BY discount_percentage DESC
LIMIT 10;


-- QUESTION 11
-- Compare sellers by average rating and total customer reviews

SELECT
seller_name,
AVG(rating) AS average_rating,
SUM(review_count) AS total_customer_reviews
FROM seller_performance
GROUP BY seller_name
ORDER BY average_rating DESC;


-- QUESTION 12
-- Sellers with more than 10,000 total customer reviews

SELECT
seller_name,
SUM(review_count) AS total_customer_reviews
FROM seller_performance
GROUP BY seller_name
HAVING SUM(review_count) > 10000
ORDER BY total_customer_reviews DESC;


-- QUESTION 13
-- Products whose discount price is higher than
-- the average discount price using a subquery

SELECT
product_id,
product_name,
discount_price
FROM flipkart_other_products
WHERE discount_price >
(
SELECT AVG(discount_price)
FROM flipkart_other_products
)
ORDER BY discount_price DESC;



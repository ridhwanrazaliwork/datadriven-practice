/* format: parquet */
CREATE TABLE fact_loan_app (
    application_id BIGINT,
    customer_sk BIGINT,
    applied_date_id INT,
    status BOOLEAN,
    is_approved BOOLEAN,
    is_funded BOOLEAN,
    offer_id INT,
    loan_id INT,
    offered_amount INT,
    funded_amount INT,
    PRIMARY KEY (application_id),
    UNIQUE (customer_sk)
);

CREATE TABLE dim_customer (
    customer_sk BIGINT,
    credit_segment TEXT,  /* no type on the canvas */
    PRIMARY KEY (customer_sk)
);

CREATE TABLE dim_date (
    date_id INT,
    full_date DATE,
    month_name INT,
    year INT,
    PRIMARY KEY (date_id)
);

ALTER TABLE fact_loan_app
    ADD FOREIGN KEY (customer_sk) REFERENCES dim_customer (customer_sk);

ALTER TABLE fact_loan_app
    ADD FOREIGN KEY (applied_date_id) REFERENCES dim_date (date_id);

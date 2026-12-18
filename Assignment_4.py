@Query(value = """
    WITH MAPPED_COMBINATIONS AS
    (
        SELECT DISTINCT
            a.merchant_id AS merchantId,
            c.order_currency_code AS orderCurrencyCode,
            a.paymode_code AS paymodeCode
        FROM merchant_paymode_mapping a
        JOIN merchant_currency_combination_mapping b
            ON a.merchant_id = b.merchant_id
        JOIN currency_combination_master c
            ON b.currency_comb_code = c.currency_comb_code
        WHERE a.merchant_id = :merchantId
            AND a.record_status = true
            AND a.auth_status = 'A'
            AND b.record_status = true
            AND b.auth_status = 'A'

        UNION

        SELECT DISTINCT
            b.merchant_id AS merchantId,
            c.order_currency_code AS orderCurrencyCode,
            'CUMULATIVE' AS paymodeCode
        FROM merchant_currency_combination_mapping b
        JOIN currency_combination_master c
            ON b.currency_comb_code = c.currency_comb_code
        WHERE b.merchant_id = :merchantId
            AND b.record_status = true
            AND b.auth_status = 'A'
    )
    SELECT
        mc.merchantId AS merchantId,
        mc.orderCurrencyCode AS orderCurrencyCode,
        mc.paymodeCode AS paymodeCode,

        v.id AS id,
        v.aggregator_code AS aggregatorCode,
        v.is_active AS isActive,
        v.auth_status AS authStatus,
        v.maker_comment AS makerComment,
        v.checker_comment AS checkerComment,
        v.version AS version,
        v.record_status AS recordStatus

    FROM MAPPED_COMBINATIONS mc

    LEFT JOIN merchant_vvl_rule v
        ON v.merchant_id = mc.merchantId
        AND v.order_currency_code = mc.orderCurrencyCode
        AND v.paymode_code = mc.paymodeCode
        AND v.record_status = true

    ORDER BY mc.orderCurrencyCode, mc.paymodeCode
    """,
    countQuery = """
    WITH MAPPED_COMBINATIONS AS
    (
        SELECT DISTINCT
            a.merchant_id,
            c.order_currency_code,
            a.paymode_code
        FROM merchant_paymode_mapping a
        JOIN merchant_currency_combination_mapping b
            ON a.merchant_id = b.merchant_id
        JOIN currency_combination_master c
            ON b.currency_comb_code = c.currency_comb_code
        WHERE a.merchant_id = :merchantId
            AND a.record_status = true
            AND a.auth_status = 'A'
            AND b.record_status = true
            AND b.auth_status = 'A'

        UNION

        SELECT DISTINCT
            b.merchant_id,
            c.order_currency_code,
            'CUMULATIVE'
        FROM merchant_currency_combination_mapping b
        JOIN currency_combination_master c
            ON b.currency_comb_code = c.currency_comb_code
        WHERE b.merchant_id = :merchantId
            AND b.record_status = true
            AND b.auth_status = 'A'
    )
    SELECT COUNT(*)
    FROM MAPPED_COMBINATIONS
    """,
    nativeQuery = true)
Page<MerchantVvlProjection> findMerchantVvlDetails(
    @Param("merchantId") String merchantId,
    Pageable pageable
);

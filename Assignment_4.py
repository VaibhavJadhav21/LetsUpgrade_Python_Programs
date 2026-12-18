@Query(value = """
    SELECT DISTINCT
        c.orderCurrencyCode AS orderCurrencyCode,
        r.id AS id,
        m.merchantId AS merchantId,
        r.aggregatorCode AS aggregatorCode,
        r.isActive AS isActive,
        r.thresholdAmountAction AS thresholdAmountAction,
        r.thresholdAmount AS thresholdAmount,
        r.dormancyAction AS dormancyAction,
        r.dormancyDays AS dormancyDays,
        r.dayCardTxnCountAction AS dayCardTxnCountAction,
        r.dayCardTxnCount AS dayCardTxnCount,
        r.dayCardTxnAmountAction AS dayCardTxnAmountAction,
        r.dayCardTxnAmount AS dayCardTxnAmount,
        r.authStatus AS authStatus,
        r.makerComment AS makerComment,
        r.checkerComment AS checkerComment,
        r.version AS version,
        CASE WHEN r.id IS NOT NULL THEN true ELSE false END AS isMapped,
        r.recordStatus AS recordStatus

    FROM MerchantCurrencyCombinationMapping m

    JOIN CurrencyCombinationMaster c
        ON c.currencyCombCode = m.currencyCombCode

    LEFT JOIN MerchantRfc r
        ON r.merchantId = m.merchantId
        AND r.orderCurrencyCode = c.orderCurrencyCode
        AND r.recordStatus = true

    WHERE m.merchantId = :merchantId
        AND m.recordStatus = true
        AND m.authStatus = 'A'
    """,

    countQuery = """
    SELECT COUNT(DISTINCT c.orderCurrencyCode)
    FROM MerchantCurrencyCombinationMapping m
    JOIN CurrencyCombinationMaster c
        ON c.currencyCombCode = m.currencyCombCode
    WHERE m.merchantId = :merchantId
        AND m.recordStatus = true
        AND m.authStatus = 'A'
    """
)
Page<MerchantRfcProjection> findMerchantRfcDetails(
    @Param("merchantId") String merchantId,
    Pageable pageable
);

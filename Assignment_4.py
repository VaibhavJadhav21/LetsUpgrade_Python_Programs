@Query(value = """
    SELECT CASE
        WHEN COUNT(DISTINCT CASE
            WHEN (STAGE_NUM = 1 AND STATUS = 'SUBMITTED')
              OR (STAGE_NUM = 2 AND STATUS = 'INTERESTED')
              OR (STAGE_NUM BETWEEN 3 AND 13 AND STATUS = 'APPROVED')
            THEN STAGE_NUM
        END) = 13
        AND COUNT(CASE
            WHEN STAGE_NUM BETWEEN 1 AND 13
             AND NOT (
                    (STAGE_NUM = 1 AND STATUS = 'SUBMITTED')
                 OR (STAGE_NUM = 2 AND STATUS = 'INTERESTED')
                 OR (STAGE_NUM BETWEEN 3 AND 13 AND STATUS = 'APPROVED')
             )
            THEN 1
        END) = 0
        THEN 1
        ELSE 0
    END
    FROM MIF_JOURNEY
    WHERE MERCHANT_MF_ID = :mifId
    """, nativeQuery = true)
Boolean checkJourneyStages(@Param("mifId") String mifId);






@Query(value = """
    SELECT CASE
        WHEN COUNT(DISTINCT CASE
            WHEN (STAGE_NUM = 1 AND STATUS = 'SUBMITTED')
              OR (STAGE_NUM = 2 AND STATUS = 'INTERESTED')
              OR (STAGE_NUM BETWEEN 3 AND 13 AND STATUS = 'APPROVED')
            THEN STAGE_NUM
        END) = 13
        THEN 1
        ELSE 0
    END
    FROM MIF_JOURNEY
    WHERE MERCHANT_MF_ID = :mifId
    """, nativeQuery = true)
Boolean checkJourneyStages(@Param("mifId") String mifId);


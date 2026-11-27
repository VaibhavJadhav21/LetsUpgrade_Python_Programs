@Query(value = """
    SELECT S.STAGE_NAME
    FROM MERCHANT_ONBOARDING_STAGES_MASTER S
    WHERE S.JOURNEY_TYPE = 'ONBOARDING'
      AND S.STAGE_NUM BETWEEN 1 AND 13
      AND NOT EXISTS (
          SELECT 1
          FROM MIF_JOURNEY M
          WHERE M.MERCHANT_MIF_ID = :mifId
            AND M.STAGE_NUM = S.STAGE_NUM
            AND (
                (S.STAGE_NUM = 1 AND M.STATUS = 'SUBMITTED')
                OR
                (S.STAGE_NUM = 2 AND M.STATUS = 'INTERESTED')
                OR
                (S.STAGE_NUM BETWEEN 3 AND 13
                    AND M.STATUS = 'APPROVED')
            )
      )
    ORDER BY S.STAGE_NUM
    """, nativeQuery = true)
List<String> findIncompleteStageNames(@Param("mifId") String mifId);

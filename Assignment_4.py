public void activateMerchant(String mId) {

    logger.info("Stage wise merchant journey DTO");

    String mifId = onboardingStageDao.getMifId(mId);

    boolean areAllStagesCompleted = Arrays.stream(OnboardingStage.values())
            .allMatch(stage -> {

                MIFJourneyDto journeyDto =
                        onboardingStageDao.getJourneyStage(mifId, stage.getStageNum());

                return journeyDto != null
                        && onboardingStageDao.isAllStepCompleted(mifId, journeyDto.getId());
            });

    boolean isFullyConfigured =
            merchantCurrencyCombinationMappingRepository.isFullyConfigured(mId);

    if (areAllStagesCompleted && isFullyConfigured) {

        MerchantInfo merchantInfo = merchantInfoRepository.findByMid(mId);

        if (merchantInfo != null) {
            merchantInfo.setIsActive("Y");
            merchantInfo.setActivateAt(new Date());

            merchantInfoRepository.save(merchantInfo);

            logger.info("Merchant activated successfully for MID: {}", mId);
        }
    }
}

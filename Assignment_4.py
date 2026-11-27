public List<String> getIncompleteStageNames(String mifId) {
    return mifJourneyRepository.findIncompleteStageNames(mifId);
}



String mifId = onboardingStageDao.getMifId(mId);

List<String> incompleteStages =
        adminMerchantOnboardingDao.getIncompleteStageNames(mifId);

boolean configured =
        adminMerchantOnboardingDao.isMerchantFullyConfigured(mId);

if (!incompleteStages.isEmpty() || !configured) {

    String errorMessage = "";

    if (!incompleteStages.isEmpty()) {
        errorMessage = "Please complete following stages: "
                + String.join(", ", incompleteStages);
    }

    if (!configured) {
        errorMessage += " Please complete merchant configuration.";
    }

    throw new AdminPortalException(
            NOT_FOUND_ERROR_CODE, errorMessage);
}

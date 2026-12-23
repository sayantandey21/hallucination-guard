SAMPLES = {
    "Cloud Security Incident Report": {
        "source": (
            "On November 14, 2026, an internal API gateway in the ap-south-1 region experienced "
            "a 22-minute outage caused by a misconfigured rate-limiting rule deployed at 10:15 UTC. "
            "No customer PII or authentication tokens were exposed during the incident. "
            "The engineering team rolled back the configuration at 10:37 UTC, restoring 100% of traffic. "
            "A post-mortem review recommended adding automated canary checks before pushing firewall changes."
        ),
        "answer": (
            "An internal API gateway in the ap-south-1 region suffered a 22-minute outage on November 14, 2026. "
            "The outage was triggered by a misconfigured rate-limiting rule pushed at 10:15 UTC. "
            "Over 15,000 customer authentication tokens were leaked to an external IP during the window. "
            "Engineers rolled back the change at 10:37 UTC to restore full traffic. "
            "The company also decided to migrate all servers to a different cloud provider immediately."
        ),
    },
    "Machine Learning Model Summary": {
        "source": (
            "The LightGBM model was trained on 85,000 labeled transaction records using an 80/20 stratified split. "
            "After hyperparameter tuning with Optuna, the model achieved a precision of 0.91, recall of 0.84, "
            "and an F1-score of 0.87 on the holdout test set. Average inference latency was measured at 4.2 milliseconds "
            "per batch of 100 rows on a standard CPU instance."
        ),
        "answer": (
            "The LightGBM model was trained on 85,000 labeled transaction records with an 80/20 stratified split. "
            "It achieved an F1-score of 0.87 on the holdout test set with 0.91 precision. "
            "The model requires an NVIDIA A100 GPU to run inference in under 5 milliseconds. "
            "Hyperparameter tuning was performed using Optuna."
        ),
    },
    "Space Exploration Brief": {
        "source": (
            "ISRO's Chandrayaan-3 mission successfully achieved a soft landing near the Moon's south polar region "
            "on August 23, 2023. The lander, Vikram, deployed the Pragyan rover, which analyzed lunar soil composition "
            "and confirmed the presence of sulfur along with other elements such as aluminum, calcium, and iron."
        ),
        "answer": (
            "Chandrayaan-3 landed near the Moon's south polar region on August 23, 2023. "
            "The Pragyan rover was deployed by the Vikram lander and confirmed the presence of sulfur in lunar soil. "
            "The mission returned 40 kilograms of lunar rock samples back to Earth."
        ),
    },
}
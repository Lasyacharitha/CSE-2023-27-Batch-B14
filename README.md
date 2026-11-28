# AgriWaste AI
## AI-Based Prediction of Post-Harvest Crop Loss

### Project Overview
AgriWaste AI explores machine learning techniques for understanding post-harvest crop losses and environmental conditions affecting crop storage.

The project investigates classical machine learning models and plans to explore quantum machine learning as a future experimental extension.

### Objectives
- Analyze agricultural and post-harvest datasets.
- Study environmental conditions affecting crop storage.
- Develop classical machine learning models.
- Evaluate model performance and generalization.
- Explore quantum machine learning.
- Work towards an explainable agricultural decision-support system.

### Technologies
- Python
- Pandas
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn

### Project Structure
- data/raw: Original datasets
- data/processed: Cleaned datasets
- data/documentation: Dataset documentation and experiment records
- reports: Results, metrics and visualizations
- src/preprocessing: Data cleaning and analysis scripts
- src/models: Machine learning models

### Datasets
1. NABCONS post-harvest crop-loss dataset.
   https://www.pib.gov.in/Pressreleaseshare.aspx?PRID=2151371&lang=2&reg=48

2. Mendeley fruit storage environmental dataset.
   https://data.mendeley.com/datasets/czz68d9fwj/1

3. Tomato post-harvest experiment dataset.
   https://zenodo.org/records/15856413

### Classical Models
- Random Forest Classifier
- XGBoost Classifier

### Current Experimental Results
Fruit environmental-condition classification using stratified 5-fold cross-validation:

| Metric | Random Forest | XGBoost |
|---|---:|---:|
| Accuracy | 99.61% | 99.54% |
| Balanced Accuracy | 99.62% | 99.56% |
| BAD Precision | 99.35% | 99.27% |
| BAD Recall | 99.75% | 99.69% |
| BAD F1-score | 99.55% | 99.48% |

Important: These results represent GOOD/BAD environmental-condition classification, not direct prediction of crop weight loss or shelf life. Generalization experiments show limitations across fruit types.

### Setup
Create a virtual environment:

    python -m venv .venv

Activate it:

    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

### Execution
Run preprocessing:

    python src/preprocessing/clean_dataset.py

Run descriptive analysis:

    python src/preprocessing/analyze_dataset.py

Run Random Forest:

    python src/models/random_forest.py

Run XGBoost:

    python src/models/xgboost_model.py

### Research Limitations
- Environmental labels are not measured crop-loss percentages.
- The independence of sensor observations is uncertain.
- Some fruit types show limited generalization.
- Aggregate crop-loss data cannot independently train an environment-based loss prediction model.
- Further measured post-harvest loss data is required.

### Future Work
- Investigate quantum machine learning.
- Compare classical and quantum models under controlled conditions.
- Explore explainable AI.
- Investigate crop-specific shelf-life estimation.
- Develop market-aware storage and selling recommendations.

### Project Status
Current work focuses on dataset investigation, preprocessing, exploratory analysis, classical model evaluation and reproducibility. Quantum experiments and decision-support development are planned for subsequent stages.

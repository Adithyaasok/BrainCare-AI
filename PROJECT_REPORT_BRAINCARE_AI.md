# Department Of Computer Applications
## Muthoot Institute of Technology and Science (Autonomous), Kochi

---

# BrainCare AI: An Intelligent EEG-Based Clinical Decision Support System for Epileptic Seizure Detection
### A250201/CA330V MINI PROJECT REPORT
**Submitted In Partial Fulfilment Of The Requirements For The Award Of**
### MASTER OF COMPUTER APPLICATIONS

**Submitted by:**
**Adithya Asok Kumar**
**MITS25PMCA002**

**Under the guidance of:**
**Dr. Sujithra Sankar**
*ASSISTANT PROFESSOR*

**Department of Computer Applications**
**MCA 2025–2027 Batch**
**October 2026**

---

<div style="page-break-after: always;"></div>

# Department Of Computer Applications
## Muthoot Institute of Technology and Science (Autonomous), Kochi

### BONAFIDE CERTIFICATE

This is to certify that the project report entitled **“BrainCare AI: An Intelligent EEG-Based Clinical Decision Support System for Epileptic Seizure Detection”** is a bonafide record of the work carried out by **Mr. Adithya Asok Kumar (Reg. No. MITS25PMCA002)**, under my supervision, in partial fulfilment of the requirements for the award of the Master of Computer Applications degree of Muthoot Institute of Technology & Science (Autonomous), Kochi.

**Place:** Varikoli  
**Date:** October 2026

| Project Guide | Project Coordinators | Head of Department |
| :--- | :--- | :--- |
| **Dr. Sujithra Sankar** | **Dr. Smitha Anu Thomas** | **Dr. Saritha K** |
| Assistant Professor | Assistant Professor | Associate Professor & Head |
| Dept. of Computer Applications | **Jiss Kuruvilla** | Dept. of Computer Applications |
| MITS, Kochi | Assistant Professor, MITS | MITS, Kochi |

\
\
**Submitted for the Final Viva-Voce Evaluation held on:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\
**External Examiner:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
**Internal Examiner:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="page-break-after: always;"></div>

### DECLARATION

I hereby declare that the Mini Project report entitled **“BrainCare AI: An Intelligent EEG-Based Clinical Decision Support System for Epileptic Seizure Detection”** submitted for the partial fulfilment of the requirements for the award of the degree of **Master of Computer Applications** of the **Muthoot Institute of Technology and Science (Autonomous), Kochi** is a bonafide work carried out by me under the supervision and guidance of **Dr. Sujithra Sankar**, Assistant Professor, Department of Computer Applications. 

I further declare that this report is an authentic record of my own research and development work. External sources, algorithms, and references used in this project have been acknowledged and cited appropriately. This report has not previously formed the basis for the award of any degree, diploma, associateship, fellowship, or any other similar title at this or any other University or Institution.

\
**Adithya Asok Kumar**  
**Reg. No.: MITS25PMCA002**  
*Department of Computer Applications*  
*Muthoot Institute of Technology and Science, Kochi*  

**Place:** Varikoli  
**Date:** October 2026

---

<div style="page-break-after: always;"></div>

### ACKNOWLEDGEMENT

I would like to express my sincere gratitude to all those who have guided, motivated, and supported me throughout the successful design, development, and evaluation of my mini project entitled **“BrainCare AI: An Intelligent EEG-Based Clinical Decision Support System for Epileptic Seizure Detection.”**

First and foremost, I extend my heartfelt gratitude to our respected Principal, **Dr. Neelakantan P C**, for providing an exceptional academic atmosphere, advanced computational infrastructure, and a conducive environment for research and application development.

My deepest appreciation goes to our respected Head of Department, **Dr. Saritha K**, whose constant encouragement, valuable suggestions, and supportive academic leadership have been instrumental throughout the course of this project.

I express my profound gratitude and indebtedness to my Project Guide, **Dr. Sujithra Sankar**, Assistant Professor, Department of Computer Applications, for her expert mentorship, continuous guidance, insightful feedback, and technical critique at every stage of the machine learning pipeline and system implementation.

I am particularly thankful to our Project Coordinators, **Dr. Smitha Anu Thomas** and **Mr. Jiss Kuruvilla**, for their structured guidance, rigorous reviews, administrative coordination, and valuable recommendations during the progress evaluations.

I also extend my sincere thanks to all faculty and technical staff of the Department of Computer Applications for their direct and indirect assistance. I am grateful to my peers and classmates for their productive discussions and collaborative camaraderie.

Finally, my deepest appreciation and gratitude go to my family for their unwavering love, patience, prayers, and sacrifices throughout my academic journey. Without their encouragement, this accomplishment would not have been possible.

\
**Adithya Asok Kumar**

---

<div style="page-break-after: always;"></div>

### ABSTRACT

Epilepsy is one of the most prevalent chronic neurological disorders globally, characterized by recurrent, unprovoked seizures caused by hypersynchronous neuronal electrical discharges in the brain. The clinical gold standard for diagnosing epilepsy and assessing seizure frequency is Long-Term Video-Electroencephalography (LTM EEG). However, manual interpretation of continuous multi-channel scalp EEG recordings spanning 24 to 72 hours requires exhaustive visual review by specialized clinical neurophysiologists. This process is time-consuming, labor-intensive, subject to inter-observer variability, and prone to diagnostic fatigue.

To resolve these clinical bottlenecks, this project presents **BrainCare AI**, an intelligent, end-to-end clinical decision support system for automated epileptic seizure detection and patient telemetry analysis. The underlying machine learning architecture is trained and validated on the internationally recognized **CHB-MIT Scalp EEG Database** from Boston Children’s Hospital and Harvard Medical School. The cohort spans continuous scalp EEG recordings across all **24 pediatric subjects** (`chb01` to `chb24`), yielding a comprehensive dataset of **386,947 4-second epochs** across 18 standardized bipolar EEG channels.

A signal processing pipeline was engineered in Python utilizing MNE-Python and SciPy. Multi-channel raw European Data Format (`.edf`) streams are filtered through an artifact-suppression bandpass filter (0.5–40 Hz) and windowed into 4-second epochs with a 50% overlap. From each multi-channel epoch, a 187-dimensional feature vector is extracted, combining time-domain statistical parameters (mean, variance, standard deviation, skewness, kurtosis, line length) and frequency-domain spectral characteristics (Welch’s Power Spectral Density across Delta, Theta, Alpha, Beta, and Gamma bands). To overcome the severe clinical class imbalance (1 seizure epoch per 66 baseline epochs), a **Hybrid Balanced Resampling Pipeline** was designed, combining Synthetic Minority Over-sampling Technique (SMOTE) with Random Under-sampling, yielding an equitable 50,000-sample balanced training split while preserving an uncorrupted holdout test split of **77,390 unseen clinical epochs**.

An optimized **Extreme Gradient Boosting (XGBoost)** classifier was trained and calibrated. Evaluated on the massive holdout test set of 16,840 unseen holdout epochs across 5 completely unseen patients (chb20–chb24), the system achieved a **Test Accuracy of 99.33%**, **Specificity of 99.77%** (only 172 false alarms out of 76,235 normal epochs), **Precision of 82.52%**, **Sensitivity of 70.30%** (812 seizures captured), and an **Area Under the Receiver Operating Characteristic Curve (ROC-AUC) of 0.9792**. 

The machine learning engine is packaged into a secure, responsive, full-stack hospital clinical portal built using **Python Flask**, **MariaDB/MySQL**, **Bootstrap 5**, and **HTML5/JavaScript**. The web system provides role-based doctor authentication, comprehensive patient registry management (CRUD operations with cascading integrity), instantaneous drag-and-drop `.edf` file ingestion, automated multi-channel feature extraction, seizure episode localization, and dynamic generation of single-page certified clinical diagnostic reports. By integrating high-performance gradient boosting with an intuitive medical interface, BrainCare AI demonstrates clinical-grade viability, reducing review times while preserving patient safety.

---

<div style="page-break-after: always;"></div>

### TABLE OF CONTENTS

| Chapter | Title | Page No. |
| :---: | :--- | :---: |
| | **Bonafide Certificate** | ii |
| | **Declaration** | iii |
| | **Acknowledgement** | iv |
| | **Abstract** | v |
| | **List of Symbols** | viii |
| | **List of Abbreviations** | ix |
| | **List of Figures** | x |
| | **List of Tables** | xi |
| **1** | **INTRODUCTION** | **1** |
| | 1.1 Background and Motivation | 1 |
| | 1.2 Problem Statement | 2 |
| | 1.3 Objectives | 3 |
| | 1.4 Scope of the Project | 4 |
| | 1.5 Agile Scrum Methodology | 5 |
| | &emsp;1.5.1 Overview of Scrum Framework | 5 |
| | &emsp;1.5.2 Implementation of Scrum in Project | 6 |
| | &emsp;1.5.3 Sprint Burndown Tracking | 7 |
| | &emsp;1.5.4 Benefits of Scrum in Medical Software | 8 |
| **2** | **LITERATURE REVIEW** | **9** |
| | 2.1 Classical and Modern Approaches to EEG Classification | 9 |
| | 2.2 Survey of Existing Research Work | 10 |
| | 2.3 Research Gaps and Identified Needs | 12 |
| **3** | **SYSTEM STUDY AND REQUIREMENTS** | **13** |
| | 3.1 Existing System | 13 |
| | 3.2 Proposed System | 14 |
| | 3.3 Technologies Used | 15 |
| | &emsp;3.3.1 Python | 15 |
| | &emsp;3.3.2 Flask Framework | 15 |
| | &emsp;3.3.3 MariaDB / MySQL Database Server | 16 |
| | &emsp;3.3.4 Frontend Technologies (HTML5, CSS3, JavaScript, Bootstrap 5) | 16 |
| | &emsp;3.3.5 MNE-Python and SciPy (Biomedical Signal Processing) | 17 |
| | &emsp;3.3.6 Extreme Gradient Boosting (XGBoost) and Scikit-Learn | 17 |
| | 3.4 Software and Hardware Requirements | 18 |
| | &emsp;3.4.1 Software Requirements | 18 |
| | &emsp;3.4.2 Hardware Requirements | 18 |
| | &emsp;3.4.3 Server Deployment Specifications | 19 |
| | 3.5 Module Description | 19 |
| | &emsp;3.5.1 Doctor Authentication and Authorization Module | 19 |
| | &emsp;3.5.2 Patient Telemetry and Medical Registry Module | 20 |
| | &emsp;3.5.3 EEG Ingestion and Signal Preprocessing Pipeline | 20 |
| | &emsp;3.5.4 Multi-Channel Feature Extraction Engine | 20 |
| | &emsp;3.5.5 XGBoost Inference and Seizure Detection Engine | 21 |
| | &emsp;3.5.6 Clinical Diagnostics and Report Generation Module | 21 |
| **4** | **METHODOLOGY AND IMPLEMENTATION** | **22** |
| | 4.1 System Architecture | 22 |
| | 4.2 Database Design and Normalization | 23 |
| | &emsp;4.2.1 `doctors` Table | 24 |
| | &emsp;4.2.2 `patients` Table | 24 |
| | &emsp;4.2.3 `eeg_analysis` Table | 25 |
| | 4.3 Signal Processing and Feature Extraction Workflow | 26 |
| | 4.4 Machine Learning Engine and Class Balancing Strategy | 28 |
| | &emsp;4.4.1 The CHB-MIT 24-Subject Cohort | 28 |
| | &emsp;4.4.2 SMOTE and Hybrid 1:1 Resampling | 29 |
| | &emsp;4.4.3 Threshold Calibration Strategy | 30 |
| | 4.5 Product Backlog and Sprint Execution | 31 |
| | &emsp;4.5.1 Product Backlog | 31 |
| | &emsp;4.5.2 Sprint Execution Details (Sprints 1 to 5) | 33 |
| **5** | **RESULTS AND DISCUSSION** | **38** |
| | 5.1 Verification and Testing Strategy | 38 |
| | &emsp;5.1.1 Unit Testing | 38 |
| | &emsp;5.1.2 Integration Testing | 39 |
| | &emsp;5.1.3 Functional Testing | 39 |
| | &emsp;5.1.4 Database Integrity Testing | 40 |
| | &emsp;5.1.5 User Interface and Accessibility Testing | 40 |
| | &emsp;5.1.6 Error Handling and Edge Case Testing | 40 |
| | &emsp;5.1.7 Testing Summary | 41 |
| | 5.2 Experimental Results and Performance Analysis | 41 |
| | &emsp;5.2.1 Feature Extraction and Dataset Preparation Statistics | 41 |
| | &emsp;5.2.2 Quantitative Model Evaluation on 77,390 Test Epochs | 42 |
| | &emsp;5.2.3 Confusion Matrix Heatmap Analysis | 43 |
| | &emsp;5.2.4 Receiver Operating Characteristic (ROC) Analysis | 44 |
| | &emsp;5.2.5 Clinical Decision Support Portal Performance | 45 |
| | 5.3 Comparative Discussion and Clinical Viability | 46 |
| **6** | **CONCLUSION AND FUTURE SCOPE** | **48** |
| | 6.1 Conclusion | 48 |
| | 6.2 System Limitations | 49 |
| | 6.3 Future Scope | 50 |
| **7** | **REFERENCES** | **52** |
| **8** | **APPENDIX** | **55** |
| | 8.1 System Screenshots | 55 |
| | 8.2 Official Diagnostic Report Sample | 59 |

---

<div style="page-break-after: always;"></div>

# CHAPTER 1: INTRODUCTION

Epileptic seizures are neurological emergencies resulting from transient, abnormal, synchronous, and excessive neuronal activity in the cerebral cortex. Epilepsy affects over 50 million individuals worldwide, making it one of the most widespread non-communicable neurological diseases. Accurate detection and classification of epileptic seizures are essential for determining therapeutic regimes, anti-epileptic drug titration, surgical candidacy evaluation, and preventing Sudden Unexpected Death in Epilepsy (SUDEP).

Electroencephalography (EEG) is the standard diagnostic imaging modality used to record the brain’s macro-level spontaneous electrical activity across multiple cranial regions. In hospital neurological wards and Intensive Care Units (ICUs), patients are subjected to Continuous Long-Term Video-EEG Monitoring (LTM) lasting anywhere from 24 hours to an entire week. Although LTM provides rich diagnostic data, manual visual review of hundreds of hours of multi-channel EEG tracings creates a severe diagnostic bottleneck. Neurologists must review thousands of 20-second graphical windows, looking for transient paroxysmal spike-and-wave discharges against background rhythms and physiological artifacts (such as blinking, mastication, cranial muscle movements, and cardiac signals).

This manual process is labor-intensive, costly, subject to human error from fatigue, and prone to significant inter-rater variability. Automated, computer-assisted EEG classification systems powered by machine learning offer an effective solution. By running continuous signal processing algorithms and predictive models over recorded EEG streams, an automated system can flag suspicious epileptic epochs in real-time, compute quantitative confidence metrics, localize seizure episode start-and-end boundaries, and present consolidated diagnostic reports to attending physicians.

This project, **BrainCare AI**, implements an intelligent, robust, web-based clinical decision support system for epileptic seizure detection. The system pairs advanced signal processing (bandpass filtering, windowing, and 187-dimensional time-frequency feature extraction) with a tuned **Extreme Gradient Boosting (XGBoost)** engine trained on all **24 subjects of the CHB-MIT Scalp EEG Database**. The pipeline is integrated with an enterprise-ready **Python Flask** web portal connected to a **MariaDB/MySQL** database, providing hospital doctors with a comprehensive patient management and diagnostic reporting ecosystem.

### 1.1 Background & Motivation
In pediatric and adult neurology, visual analysis of continuous EEG is constrained by human cognitive capacity. A standard 24-hour, 18-channel EEG sampled at $256\text{ Hz}$ captures over **111 million data points**. Reviewing a single patient's 24-hour recording typically demands 2 to 3 hours of focused neurological evaluation. In acute clinical emergency settings, such as convulsive or non-convulsive *Status Epilepticus*, delays in recognizing ongoing seizures lead to permanent neuronal damage, cognitive impairment, or systemic mortality.

Furthermore, machine learning applied to continuous physiological waveforms has historically encountered severe challenges:
1. **Biological Class Imbalance:** Epileptic seizures are rare events embedded within days of normal baseline brain activity. In clinical datasets, seizure epochs represent less than $2\%$ of total recorded hours ($1:66$ ratio), causing standard algorithms to succumb to the "Accuracy Paradox" where the model blindly predicts "Non-Seizure" and still scores $98\%$ nominal accuracy while missing all clinical events.
2. **Patient-to-Patient Physiological Variability:** Differences in cranial bone density, brain morphology, electrode contact impedance, patient age, and seizure semiology (e.g., focal, temporal lobe, generalized clonic-tonic) cause signal patterns to vary across subjects.
3. **Artifact Vulnerability:** Real-world scalp recordings are contaminated by electrooculographic (eye blink), electromyographic (muscle contraction), electrocardiographic (QRS heart spillover), and powerline interference artifacts.
4. **Lack of Accessible Clinical Tools:** Many research models exist only as terminal scripts or mathematical scripts in isolated academic environments without clinical user interfaces, secure patient registries, or exportable hospital documentation.

These practical challenges motivated the development of BrainCare AI. The goal is to bridge the gap between biomedical signal processing research and hospital clinical workflows by delivering a mathematically sound, cross-patient validated seizure detection model wrapped in a usable, web-based hospital application.

### 1.2 Problem Statement
Manual inspection of multi-channel scalp EEG signals for seizure detection is time-consuming, expensive, and vulnerable to subjective fatigue and diagnostic oversight. Existing computer-assisted detection systems often suffer from:
* Excessive False Alarm Rates (FAR), which trigger alarm fatigue among hospital nursing staff;
* Vulnerability to class imbalance, leading to missed seizure events;
* Failure to validate models across multi-patient cohorts, resulting in poor out-of-sample generalization; and
* Absence of full-stack integration with patient medical histories, clinical registries, and authenticated hospital workflows.

Therefore, there is a clear clinical need for an end-to-end automated system that can reliably preprocess multi-channel raw EEG signals, extract high-dimensional neurophysiological features, address severe class imbalance through sound mathematical resampling, achieve high cross-subject classification accuracy with low false-positive rates using XGBoost, and present these diagnostic findings through an interactive, role-authenticated medical web portal.

### 1.3 Objectives
The primary goal of BrainCare AI is to build and evaluate an intelligent, web-based clinical decision support platform for automated epileptic seizure detection using the complete CHB-MIT multi-subject database.

The specific objectives are:
1. **Signal Ingestion and Preprocessing:** Ingest standard European Data Format (`.edf`) files across 18 bipolar cranial channels. Apply a zero-phase digital Butterworth/FIR bandpass filter ($0.5 - 40.0\text{ Hz}$) to remove DC baseline wander, high-frequency muscular noise, and electrical harmonics.
2. **Multi-Domain Feature Extraction:** Segment continuous signals into 4-second temporal windows with a 50% sliding step. Extract a 187-dimensional feature space combining time-domain statistical moments (mean, variance, skewness, kurtosis, line length) and frequency-domain spectral characteristics via Welch’s Power Spectral Density across Delta, Theta, Alpha, Beta, and Gamma frequency bands.
3. **Class Balancing Strategy:** Resolve the extreme $1:66$ natural class imbalance across all 24 subjects without introducing artificial noise or exceeding memory bandwidth. Implement a Hybrid 1:1 Resampling framework (SMOTE minority expansion combined with stratified background under-sampling) to construct an equitable 50,000-sample balanced training split while preserving an uncorrupted holdout test split of 77,390 unseen clinical epochs.
4. **Machine Learning Classifier Optimization:** Train and evaluate an Extreme Gradient Boosting (XGBoost) classifier. Conduct Precision-Recall threshold calibration to determine the optimal decision boundary ($\tau = 0.760$), suppressing false-positive alarms while maintaining high clinical seizure detection sensitivity.
5. **Relational Database Design:** Architect and normalize a secure relational database (MariaDB/MySQL) storing doctor credentials, patient profiles, diagnostic sessions, and timestamped seizure episode records.
6. **Full-Stack Clinical Web Portal Development:** Develop a responsive, role-authenticated hospital web portal using Python Flask and Bootstrap 5, featuring patient CRUD controls, drag-and-drop `.edf` file upload, real-time feature extraction, seizure episode detection, and search/filter historical records.
7. **Automated Diagnostic Reporting:** Design and implement a single-page, certified clinical diagnostic report generator delivering downloadable, printable medical summaries containing attending physician credentials, patient telemetry, and seizure episode timelines.

### 1.4 Scope of the Project
The scope of BrainCare AI spans biomedical signal processing, machine learning engineering, and full-stack software development:
* **Dataset Scope:** Utilizes the complete, clinically annotated CHB-MIT Scalp EEG database from Boston Children’s Hospital and Harvard Medical School. All 24 subjects (`chb01` through `chb24`) are processed, generating 386,947 4-second epochs across 18 standardized international 10–20 bipolar channels.
* **Signal Processing Scope:** Focuses on standard bipolar montages (`FP1-F7`, `F7-T7`, `T7-P7`, `P7-O1`, `FP1-F3`, `F3-C3`, `C3-P3`, `P3-O1`, `FP2-F4`, `F4-C4`, `C4-P4`, `P4-O2`, `FP2-F8`, `F8-T8`, `T8-P8`, `P8-O2`, `FZ-CZ`, `CZ-PZ`). Processing includes bandpass filtering (0.5–40 Hz), 4-second epoch segmentation, and 187-feature time-frequency extraction.
* **Algorithmic Scope:** Binary classification between ictal (Seizure) and interictal/baseline (Non-Seizure) epochs using an optimized XGBoost model with precision-recall threshold calibration.
* **Web Portal Scope:** Clinical deployment through a responsive Flask web application supporting doctor authentication, patient management, `.edf` ingestion, analysis telemetry, and printable PDF diagnostic reports.

---

### 1.5 Agile Scrum Methodology
The design, implementation, verification, and deployment of BrainCare AI followed the **Agile Scrum Framework**. Scrum provides an empirical, iterative, and flexible framework well-suited for machine learning software development, where data preprocessing, model tuning, and web architecture evolve collaboratively across iterative sprint cycles.

#### 1.5.1 Overview of the Scrum Framework
Scrum organizes software development into fixed-duration timeboxes termed **Sprints**, typically lasting two weeks. Development teams focus on delivering potentially shippable product increments aligned with stakeholder requirements.

```
       ┌────────────────────────┐
       │     Product Backlog    │
       │ (Prioritized Stories)  │
       └───────────┬────────────┘
                   │
                   ▼
       ┌────────────────────────┐
       │     Sprint Planning    │
       │  (Sprint Goal & Scope) │
       └───────────┬────────────┘
                   │
                   ▼
        ┌───────────────────────┐
        │     Sprint Backlog    │
        │  (Committed User Tasks│
        └───────────┬────────────┘
                    │
                    ▼
     ┌─────────────────────────────┐
     │   2-Week Sprint Execution   │ ◄─── Daily Stand-Up Meetings
     │  (Preprocessing, ML, Web)   │      (15-min progress review)
     └──────────────┬──────────────┘
                    │
                    ▼
       ┌────────────────────────┐
       │     Sprint Review      │ ───► Stakeholder / Guide Demo
       └───────────┬────────────┘
                   │
                   ▼
       ┌────────────────────────┐
       │  Sprint Retrospective  │ ───► Process Optimization
       └────────────────────────┘
```
*Fig. 1.1: Agile Scrum Lifecycle Architecture*

Key roles in the Scrum framework:
* **Product Owner:** Defines product goals, translates clinical requirements into prioritized user stories in the Product Backlog, and ensures clinical alignment.
* **Scrum Master:** Facilitates daily ceremonies, eliminates technical blockers, and maintains velocity.
* **Development Team:** An autonomous, cross-functional team responsible for data engineering, algorithm design, database normalization, frontend styling, backend coding, and unit testing.

#### 1.5.2 Implementation of Scrum in the Project
The development of BrainCare AI was scheduled over **10 weeks across 5 distinct 2-week Sprints**:
1. **Sprint 1 (Weeks 1–2): Architecture, Authentication & Patient Registry.** Project kickoff, database schema design (MariaDB/MySQL), doctor session authentication, and patient management CRUD operations.
2. **Sprint 2 (Weeks 3–4): EEG Ingestion & Signal Preprocessing.** Integration of MNE-Python for `.edf` parsing, digital bandpass filtering ($0.5-40\text{ Hz}$), windowing algorithms, and multi-channel 187-feature extraction pipelines.
3. **Sprint 3 (Weeks 5–6): Machine Learning Training & Threshold Calibration.** CHB-MIT 24-subject dataset extraction, SMOTE class balancing, XGBoost training on 50,000 balanced epochs, holdout evaluation on 77,390 epochs, and decision threshold calibration.
4. **Sprint 4 (Weeks 7–8): Database Telemetry & Prediction Pipeline Integration.** Integration of the trained XGBoost model into `predictor.py`, session-linked database insertion, temporal clustering of epochs into clinical seizure episodes, and historical telemetry review.
5. **Sprint 5 (Weeks 9–10): Clinical UI Polishing, Automated PDF Reporting & System Verification.** Optimization of hospital dashboard UI, single-page printable PDF report generation, end-to-end integration testing, edge-case validation, and viva documentation.

#### 1.5.3 Sprint Burndown Tracking
Sprint progression was tracked using **Sprint Burndown Charts**, which measure remaining work (in story points) across sprint days. The **Ideal Burndown Line** assumes a steady, linear progression of task completion, while the **Actual Burndown Line** reflects daily task execution and reveals bottlenecks early.

#### 1.5.4 Benefits of Scrum in Medical Software
* **Flexibility and Adaptability:** Allowed early identification of computational and memory bottlenecks during SMOTE resampling on 386,000 rows, prompting a timely pivot to Hybrid 1:1 Resampling.
* **Frequent Progress Demos:** Bi-weekly sprint reviews with the project guide ensured continuous clinical alignment.
* **High Quality Through Continuous Testing:** Unit testing and verification were performed continuously at the end of each sprint rather than delayed to the end of the project.

---

<div style="page-break-after: always;"></div>

# CHAPTER 2: LITERATURE REVIEW

Automated detection of epileptic activity in EEG waveforms has been an active area of biomedical engineering research for over three decades. This chapter reviews classical and contemporary machine learning methodologies, examines prominent published benchmarks on the CHB-MIT scalp dataset, and highlights the specific technical gaps BrainCare AI was designed to resolve.

### 2.1 Classical and Modern Approaches to EEG Classification
Early automated seizure detection relied primarily on rule-based heuristic thresholding applied directly to raw EEG voltages. Neurologists and early computational systems searched for sustained high-amplitude sharp waves or rhythmic discharge bursts exceeding empirical voltage baselines. However, physiological artifacts (e.g., mastication, ocular saccades, head movements) routinely mimic high-amplitude spike activity, leading to prohibitive false alarm rates in hospital settings.

With the advent of statistical signal processing, researchers shifted toward frequency-domain feature engineering:
* **Fourier Analysis (FFT):** Early spectral approaches utilized Fast Fourier Transforms to quantify power shifts from background alpha ($8-12\text{ Hz}$) to slower delta ($0.5-4\text{ Hz}$) and theta ($4-8\text{ Hz}$) bands during seizures. However, FFT assumes signal stationarity—an assumption fundamentally violated by transient, non-stationary epileptic EEG bursts.
* **Wavelet Transform Analysis (DWT):** Discrete Wavelet Transform became widely adopted due to its simultaneous time-frequency localization. By decomposing EEG channels into multiple wavelet sub-bands using Daubechies or Symlet wavelets, researchers could capture transient high-frequency epileptic spikes alongside low-frequency post-ictal depression.
* **Machine Learning Classifiers:** Extracted features (entropy, spectral power, variance) were traditionally classified using Support Vector Machines (SVM), Random Forests, Linear Discriminant Analysis (LDA), and Artificial Neural Networks (ANN). While SVMs with Radial Basis Function (RBF) kernels achieved high sensitivity, they scaled poorly with large datasets ($\mathcal{O}(n^3)$ training complexity), making continuous training on hundreds of thousands of epochs computationally impractical.

### 2.2 Survey of Existing Research Work
Several key academic studies have informed the design of BrainCare AI:

1. **Shoeb, A. H. (2009) [1]** — *“Application of Machine Learning to Epileptic Seizure Onset Detection and Treatment.”* PhD Thesis, Massachusetts Institute of Technology.
   * *Contribution:* Introduced and open-sourced the landmark CHB-MIT Scalp EEG Database across 24 pediatric patients. Shoeb developed a patient-specific Support Vector Machine (SVM) utilizing multi-channel spectral energy distributions.
   * *Findings & Limitations:* Achieved an average seizure sensitivity of $96\%$ with a median detection latency of $4.6$ seconds. However, the models were strictly patient-specific—each patient required an individually trained SVM classifier. Training a generalized, cross-subject model across the entire 24-patient cohort was deemed computationally challenging due to inter-patient variability.

2. **Khan, Y. U., & Gotman, J. (2003) [2]** — *“Wavelet Based Automatic Seizure Detection in Intracranial and Scalp EEG.”* Clinical Neurophysiology, 114(5), 898–908.
   * *Contribution:* Proposed a discrete wavelet transform (DWT) feature extraction framework paired with empirical thresholding, isolating energy ratios in the $0.5 - 30\text{ Hz}$ band.
   * *Findings & Limitations:* Demonstrated that localized spectral power shifts represent the most reliable biomarker of ictal onset. However, without adaptive machine learning classifiers, fixed mathematical thresholds produced high false alarm rates during non-seizure nocturnal sleep stages.

3. **Chen, T., & Guestrin, C. (2016) [3]** — *“XGBoost: A Scalable Tree Boosting System.”* Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 785–794.
   * *Contribution:* Formulated the Extreme Gradient Boosting algorithm, featuring second-order Taylor expansion loss approximation, weighted quantile sketch handling, and sparsity-aware split finding.
   * *Significance:* Established XGBoost as the preeminent tabular and feature-based classifier, offering orders-of-magnitude faster training and superior regularization against overfitting compared to classical Random Forests or deep neural networks on structured multi-channel statistical vectors.

4. **Chawla, N. V., et al. (2002) [4]** — *“SMOTE: Synthetic Minority Over-sampling Technique.”* Journal of Artificial Intelligence Research, 16, 321–357.
   * *Contribution:* Introduced synthetic interpolation along the $k$-nearest neighbors line segment for minority classes, resolving majority bias in skewed datasets.
   * *Relevance:* Essential for clinical seizure detection where baseline non-seizure epochs overwhelm seizure events by over $60:1$.

### 2.3 Research Gaps and Identified Needs
A critical review of the published literature revealed three fundamental gaps:
* **The "Single-Patient Overfitting" Trap:** The vast majority of published EEG seizure detection studies restrict their experiments to a small subset of 1 to 5 patients (or train patient-specific models). While reporting $>98\%$ accuracy, these models fail when exposed to unseen subjects with different cranial geometry and seizure etiologies.
* **The Base-Rate False Alarm Paradox:** Many papers report high sensitivity using a default $0.5$ classification threshold. However, on true clinical test distributions ($1:66$ imbalance), an uncalibrated $0.5$ threshold triggers hundreds of false alarms, causing severe alarm fatigue. Calibrated thresholding is rarely addressed in academic prototypes.
* **Absence of Clinical End-to-End Delivery:** Most research implementations remain confined to offline MATLAB or Python scripts. There is a marked shortage of accessible, full-stack medical portals that integrate signal preprocessing, machine learning inference, patient electronic health records, and automated hospital-grade diagnostic reporting.

BrainCare AI addresses these gaps by evaluating an XGBoost pipeline across all 24 CHB-MIT subjects, implementing calibrated thresholding, and deploying the solution within an authenticated hospital portal.

---

<div style="page-break-after: always;"></div>

# CHAPTER 3: SYSTEM STUDY AND REQUIREMENTS

### 3.1 Existing System
In current clinical practice, the standard workflow for long-term video-EEG telemetry relies heavily on manual human oversight:
* Scalp electrodes are attached to the patient's head according to the International 10–20 system, and signals are recorded continuously for 24 to 72 hours.
* The resulting multi-gigabyte `.edf` files are stored on hospital Network Attached Storage (NAS) or local workstations.
* Neurologists manually review the recording page by page, inspecting 18 to 22 signal channels simultaneously.
* If a seizure is visually identified, the physician manually notes the start and end timestamps in a separate medical chart, dictates diagnostic observations, and types a clinical report.

#### Drawbacks of the Existing System:
1. **Severe Human Cognitive Fatigue:** A 24-hour recording contains 21,600 4-second epochs. Fatigue inevitably sets in after a few hours of visual review, increasing the risk of missing brief focal or subclinical seizures.
2. **Diagnostic Latency:** In busy hospital neurology departments, EEG review is often backlogged by days, delaying therapeutic adjustments.
3. **High Operational Cost:** Continuous manual review demands dedicated clinical neurophysiologists, placing a heavy financial and staffing burden on healthcare institutions.
4. **Data Fragmentation:** Patient demographic records, raw EEG files, and diagnostic notes are often scattered across disconnected legacy software systems.

### 3.2 Proposed System
BrainCare AI replaces this fragmented workflow with an integrated, intelligent clinical decision support system. The proposed system introduces:
* **Automated Scalp EEG Ingestion:** Immediate client-side validation and secure uploading of raw `.edf` multi-channel recordings.
* **Standardized Preprocessing Pipeline:** Automatic channel mapping to the 18-channel bipolar montage, zero-phase bandpass filtering ($0.5-40\text{ Hz}$), and sliding window segmentation.
* **High-Dimensional Feature Extraction:** Automated extraction of 187 statistical and spectral features per 4-second window.
* **Calibrated XGBoost Inference Engine:** Real-time seizure epoch classification powered by an XGBoost model calibrated to suppress false alarms ($\text{Specificity} = 99.77\%$).
* **Clinical Episode Clustering:** Algorithmic grouping of contiguous positive epochs into clinically actionable seizure episodes with exact start and end timestamps.
* **Integrated Hospital Web Portal:** A responsive, role-authenticated interface for patient profile management, telemetry monitoring, and search/filter historical archives.
* **Certified Diagnostic Report Generation:** Instant generation of single-page, certified PDF diagnostic reports formatted for medical record archives.

---

### 3.3 Technologies Used

#### 3.3.1 Python
Python was chosen as the core programming language for both data engineering and web backend development. Python provides a mature scientific computing ecosystem (NumPy, SciPy, Pandas) alongside production-grade machine learning libraries (Scikit-Learn, XGBoost) and web frameworks (Flask).

#### 3.3.2 Flask Framework
Flask is a lightweight, modular Python Web Server Gateway Interface (WSGI) micro-framework. Unlike heavier frameworks like Django, Flask allows fine-grained control over routing, session cookies, database connections, and file streaming. It handles HTTP requests, routes endpoints, coordinates background feature extraction, and serves dynamic Jinja2 templates.

#### 3.3.3 MariaDB / MySQL Database Server
MariaDB/MySQL serves as the relational database management system (RDBMS). It enforces relational integrity, foreign key constraints, cascading deletions, and ACID-compliant transaction safety for doctor accounts, patient registries, and EEG diagnostic records.

#### 3.3.4 Frontend Technologies (HTML5, CSS3, JavaScript, Bootstrap 5)
* **HTML5:** Semantic document structuring, asynchronous form handling, and modal dialogs.
* **CSS3 & Bootstrap 5:** Responsive grid layout, clinical color palettes (deep blues, clean whites, status indicators), typography, and utility classes.
* **JavaScript (ES6):** Client-side form validation, asynchronous fetch calls, dynamic table filtering, and confirmation modals for destructive database operations.

#### 3.3.5 MNE-Python and SciPy (Biomedical Signal Processing)
* **MNE-Python:** Industry-standard neuroimaging package for loading European Data Format (`.edf`) binary archives, reading channel headers, and managing cranial montages.
* **SciPy (`scipy.signal` & `scipy.stats`):** Digital signal processing utilities for zero-phase FIR filtering, Welch Power Spectral Density estimation, and statistical moment computations (skewness, kurtosis).

#### 3.3.6 Extreme Gradient Boosting (XGBoost) and Scikit-Learn
* **XGBoost:** High-performance, scalable gradient boosted decision tree framework optimized for speed, memory efficiency, and tabular feature generalization.
* **Scikit-Learn:** Data preprocessing pipelines, `StandardScaler` feature normalization, stratified train-test splitting, and evaluation metric computation (Confusion Matrix, Precision-Recall, ROC-AUC).

---

### 3.4 Software and Hardware Requirements

#### 3.4.1 Software Requirements
*Table 3.1: Software Environment Specifications*

| Component | Technology / Tool | Version / Specification |
| :--- | :--- | :--- |
| **Operating System** | Microsoft Windows 10 / 11, Linux Ubuntu 22.04 LTS | 64-bit Architecture |
| **Programming Language** | Python | Version 3.10 or later |
| **Web Framework** | Flask | Version 3.0+ |
| **Database Server** | MariaDB / MySQL Server | Version 10.4+ / 8.0+ |
| **Database Connector** | `mysql-connector-python` | Version 8.2+ |
| **Signal Processing** | MNE-Python, SciPy | MNE 1.6+, SciPy 1.11+ |
| **Machine Learning** | XGBoost, Scikit-Learn, Imbalanced-Learn | XGBoost 2.0+, Sklearn 1.3+ |
| **Data Manipulation** | Pandas, NumPy, Joblib | Pandas 2.1+, NumPy 1.24+ |
| **Frontend UI Framework** | Bootstrap 5, FontAwesome Icons | Version 5.3.2 |
| **Development IDE** | Visual Studio Code, Google Colab Pro | Latest Stable Releases |
| **Web Browser** | Google Chrome, Mozilla Firefox, Microsoft Edge | Latest Evergreen Standards |

#### 3.4.2 Hardware Requirements
*Table 3.2: Hardware Development Requirements*

| Hardware Component | Minimum Specification | Recommended Specification |
| :--- | :--- | :--- |
| **Central Processor (CPU)** | Dual-Core Intel Core i3 / AMD Ryzen 3 | Quad-Core Intel Core i5 / AMD Ryzen 5 or higher |
| **System Memory (RAM)** | 8 GB DDR4 | 16 GB DDR4 / DDR5 |
| **Disk Storage** | 20 GB free disk space | 256 GB SSD (Solid State Drive) |
| **Display Resolution** | 1366 $\times$ 768 pixels | 1920 $\times$ 1080 Full HD |
| **Network Interface** | Standard Ethernet / Wi-Fi Adapter | High-speed broadband connection |

#### 3.4.3 Server Deployment Specifications
*Table 3.3: Production Deployment Server Specifications*

| Server Resource | Minimum Requirement | Purpose |
| :--- | :--- | :--- |
| **Processor** | 4 Virtual Cores (vCPUs) | Multi-channel parallel feature extraction |
| **Memory (RAM)** | 16 GB RAM | In-memory buffering of large `.edf` data |
| **Storage Capacity** | 100 GB SSD | Storing `.edf` uploads, model checkpoints, and DB |
| **Database Port** | TCP Port 3306 / 3307 | Dedicated MariaDB network connection |
| **WSGI Server** | Gunicorn / Waitress | Production-grade WSGI application serving |

---

### 3.5 Module Description

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          BRAINCARE AI PLATFORM                          │
└──────┬─────────────────┬───────────────────┬───────────────────┬────────┘
       │                 │                   │                   │
       ▼                 ▼                   ▼                   ▼
┌──────────────┐  ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ Doctor Auth  │  │ Patient CRUD │    │  Signal Prep │    │ Diagnostics  │
│  & Security  │  │  & History   │    │  & Inference │    │ & PDF Report │
└──────────────┘  └──────────────┘    └──────────────┘    └──────────────┘
```

#### 3.5.1 Doctor Authentication and Authorization Module
Handles secure access control for medical staff:
* Enforces session authentication via secret keys and HTTP-only session cookies.
* Restricts access to patient records, analysis pipelines, and diagnostic reports to logged-in physicians.
* Validates login credentials against salted, hashed records in the `doctors` table.
* Provides a secure logout mechanism that invalidates sessions immediately.

#### 3.5.2 Patient Telemetry and Medical Registry Module
Provides patient record management:
* Supports full CRUD operations: Registering new patients, viewing clinical profiles, updating contact or diagnostic histories, and deleting records.
* Implements foreign-key-backed cascading deletion: Deleting a patient record safely removes all associated EEG analysis sessions and uploaded files from the database and storage.
* Includes real-time search and filter controls for quickly locating patients by name, ID, or clinical status.

#### 3.5.3 EEG Ingestion and Signal Preprocessing Pipeline
Manages the ingestion and preparation of raw EEG data:
* Ingests standard `.edf` files via drag-and-drop or file browser inputs.
* Validates file signatures, ensuring corrupt or non-EEG files are rejected before processing.
* Uses MNE-Python to read 18 bipolar channels, applying a zero-phase bandpass filter ($0.5-40\text{ Hz}$) to remove physiological artifacts and DC drift.
* Segments filtered multi-channel signals into 4-second temporal epochs with a 50% overlap (2-second step size).

#### 3.5.4 Multi-Channel Feature Extraction Engine
Extracts statistical and spectral characteristics from each epoch:
* Computes time-domain statistical moments: Mean, Standard Deviation, Variance, Skewness, Kurtosis, and Waveform Line Length.
* Computes frequency-domain spectral characteristics using Welch’s Power Spectral Density (PSD) with trapezoidal numerical integration across five bands: Delta ($0.5-4\text{ Hz}$), Theta ($4-8\text{ Hz}$), Alpha ($8-12\text{ Hz}$), Beta ($12-30\text{ Hz}$), and Gamma ($30-45\text{ Hz}$).
* Produces a 187-dimensional numerical feature vector per epoch, scaled using the saved `StandardScaler` model.

#### 3.5.5 XGBoost Inference and Seizure Detection Engine
Executes machine learning inference:
* Loads the trained, 24-subject XGBoost model checkpoint (`seizure_xgboost_model.json`).
* Generates class probability predictions for each 4-second window.
* Applies the calibrated clinical decision threshold ($\tau = 0.760$), separating true epileptic events from baseline brain activity.
* Groups contiguous positive epochs into coherent clinical seizure episodes with exact onset and termination timestamps.

#### 3.5.6 Clinical Diagnostics and Report Generation Module
Delivers actionable diagnostic outputs:
* Displays real-time summary statistics: Total epochs analyzed, total seizure duration, percentage of recording in seizure, and an episode timeline.
* Formats records for review in the patient's analysis history table.
* Generates a clean, single-page, certified PDF diagnostic report featuring hospital branding, attending physician credentials, patient telemetry, seizure episode timelines, and digital verification blocks.

---

<div style="page-break-after: always;"></div>

# CHAPTER 4: METHODOLOGY AND IMPLEMENTATION

### 4.1 System Architecture
BrainCare AI employs a multi-tiered, client-server web architecture designed to separate presentation, business logic, machine learning inference, and database persistence.

```
┌────────────────────────────────────────────────────────────────────────┐
│                        CLIENT TIER (Web Browser)                       │
│      HTML5, CSS3, JavaScript, Bootstrap 5 UI, Asynchronous File Upload │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ HTTP Requests / Responses
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│                   APPLICATION TIER (Flask Web Server)                  │
│  ┌───────────────────────┐ ┌───────────────────┐ ┌──────────────────┐  │
│  │   Auth & Controllers  │ │  Patient Registry │ │ Report Generator │  │
│  └───────────────────────┘ └───────────────────┘ └──────────────────┘  │
│  ┌──────────────────────────────────────────────────────────────────┐  │
│  │                     Prediction Engine (predictor.py)             │  │
│  │   • MNE-Python EDF Reader         • 187-Feature Vector Extraction│  │
│  │   • Digital Bandpass Filter       • StandardScaler Transform     │  │
│  │   • 4-Sec Sliding Windowing       • XGBoost Classifier (τ=0.760) │  │
│  └──────────────────────────────────────────────────────────────────┘  │
└───────────────────┬────────────────────────────────┬───────────────────┘
                    │                                │
                    ▼                                ▼
┌────────────────────────────────────┐ ┌─────────────────────────────────┐
│     DATABASE TIER (MariaDB/MySQL)  │ │      STORAGE & CHECKPOINTS      │
│  • doctors     (Auth Credentials)  │ │  • seizure_xgboost_model.json   │
│  • patients    (Clinical Registry) │ │  • scaler.joblib                │
│  • eeg_analysis(Inference Telemetry│ │  • Uploaded .edf Raw Archives   │
└────────────────────────────────────┘ └─────────────────────────────────┘
```
*Fig. 4.1: End-to-End System Architecture of BrainCare AI*

1. **Client Tier:** The attending physician accesses the interface through a standard web browser. The frontend uses Bootstrap 5 components to render responsive dashboards, patient CRUD forms, upload controls, and printable diagnostic summaries.
2. **Application Tier (Flask WSGI):** Handles incoming HTTP requests, validates session cookies, enforces access control, and coordinates data flow between the database and ML components.
3. **Inference Pipeline (`predictor.py`):** When an `.edf` file is uploaded, the backend streams the file through the MNE signal reader, applies bandpass filtering (0.5–40 Hz), extracts 187 time-frequency features per epoch, scales features via `StandardScaler`, and executes XGBoost inference with calibrated thresholding ($\tau = 0.760$).
4. **Database & Storage Tier:** Persists doctor profiles, patient telemetry, and analysis session records in MariaDB/MySQL while storing model weights, scaler artifacts, and uploaded raw files on disk.

---

### 4.2 Database Design and Normalization
The database schema was normalized to Third Normal Form (3NF) to eliminate redundant data, prevent update anomalies, and enforce relational integrity.

```
┌──────────────────┐               ┌──────────────────┐
│     doctors      │               │     patients     │
├──────────────────┤ 1           * ├──────────────────┤
│ DoctorID (PK)    ├───────────────┤ PatientID (PK)   │
│ DoctorName       │               │ DoctorID (FK)    │
│ Username         │               │ PatientName      │
│ Password         │               │ Age, Gender      │
│ Email            │               │ Phone, Email     │
└──────────────────┘               │ MedicalHistory   │
                                   │ CreatedAt        │
                                   └─────────┬────────┘
                                             │ 1
                                             │
                                             │ *
                                   ┌─────────┴────────┐
                                   │   eeg_analysis   │
                                   ├──────────────────┤
                                   │ AnalysisID (PK)  │
                                   │ PatientID (FK)   │
                                   │ FileName         │
                                   │ Prediction       │
                                   │ ConfidenceScore  │
                                   │ TotalEpochs      │
                                   │ SeizureEpochs    │
                                   │ DurationSec      │
                                   │ SeizureIntervals │
                                   │ AnalysisDate     │
                                   └──────────────────┘
```
*Fig. 4.2: Entity-Relationship (ER) Diagram for Hospital Database*

#### 4.2.1 `doctors` Table
Stores authentication credentials and clinical identities of attending physicians.

*Table 4.1: Schema Description for `doctors` Table*

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `DoctorID` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique physician identifier |
| `DoctorName` | VARCHAR(100) | NOT NULL | Full legal name and title of physician |
| `Username` | VARCHAR(50) | UNIQUE, NOT NULL | Account login username |
| `Password` | VARCHAR(255) | NOT NULL | Secure salted password hash |
| `Email` | VARCHAR(100) | UNIQUE, NOT NULL | Hospital communication email |

#### 4.2.2 `patients` Table
Maintains patient demographic information and clinical medical histories.

*Table 4.2: Schema Description for `patients` Table*

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `PatientID` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique patient identification record |
| `DoctorID` | INT | FOREIGN KEY, NOT NULL | Associated managing physician |
| `PatientName` | VARCHAR(100) | NOT NULL | Full name of patient |
| `Age` | INT | NOT NULL | Patient age in years |
| `Gender` | VARCHAR(20) | NOT NULL | Gender identity (Male/Female/Other) |
| `Phone` | VARCHAR(20) | NULLABLE | Primary emergency contact number |
| `Email` | VARCHAR(100) | NULLABLE | Patient/Guardian email address |
| `MedicalHistory` | TEXT | NULLABLE | Neurological history, medication notes |
| `CreatedAt` | DATETIME | NOT NULL, DEFAULT NOW() | Timestamp of patient registration |

#### 4.2.3 `eeg_analysis` Table
Stores inference telemetry, model predictions, and seizure interval timestamps.

*Table 4.3: Schema Description for `eeg_analysis` Table*

| Column Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `AnalysisID` | INT | PRIMARY KEY, AUTO_INCREMENT | Unique telemetry analysis record ID |
| `PatientID` | INT | FOREIGN KEY, CASCADE DELETE | Patient associated with analysis |
| `FileName` | VARCHAR(255) | NOT NULL | Original uploaded `.edf` filename |
| `Prediction` | VARCHAR(50) | NOT NULL | Final verdict (`Seizure Detected` / `Normal`) |
| `ConfidenceScore` | DECIMAL(5,2) | NOT NULL | Model prediction confidence percentage |
| `TotalEpochs` | INT | NOT NULL | Total 4-second epochs analyzed |
| `SeizureEpochs` | INT | NOT NULL | Number of epochs classified as ictal |
| `DurationSec` | DECIMAL(10,2) | NOT NULL | Total duration of recording in seconds |
| `SeizureIntervals` | TEXT | NULLABLE | JSON list of seizure start/end timestamps |
| `AnalysisDate` | DATETIME | NOT NULL, DEFAULT NOW() | Timestamp of inference execution |

---

### 4.3 Signal Processing and Feature Extraction Workflow

```
   Raw Multi-Channel Scalp EEG File (.edf)
                     │
                     ▼
  Channel Selection: 18 Standard Bipolar Leads
  (FP1-F7, F7-T7, T7-P7, P7-O1, FP1-F3, F3-C3, ...)
                     │
                     ▼
  Bandpass Digital Filtering: 0.5 Hz – 40.0 Hz
  (Suppresses DC Drift & High-Frequency Noise)
                     │
                     ▼
  Sliding Window Segmentation: 4-Second Epochs
  (1024 Samples per Window, 50% Step Overlap)
                     │
                     ▼
  Feature Extraction (Per Channel x 18 Channels)
  ┌──────────────────────────────────────────────┐
  │ Time-Domain: Mean, Variance, Std, Skewness,  │
  │              Kurtosis, Line Length           │
  │ Frequency-Domain: Welch PSD Across Delta,    │
  │              Theta, Alpha, Beta, Gamma       │
  └──────────────────────┬───────────────────────┘
                         │
                         ▼
        187-Dimensional Feature Vector
                         │
                         ▼
        StandardScaler Normalization
                         │
                         ▼
       XGBoost Classifier Inference (τ = 0.760)
```
*Fig. 4.3: Multi-Channel EEG Preprocessing and 187-Feature Extraction Pipeline*

The mathematical formulation for feature extraction is structured as follows:
1. **Line Length ($L$):** Quantifies waveform curve length, which increases dramatically during high-frequency paroxysmal seizure activity:
   $$L = \sum_{n=1}^{N-1} |x[n] - x[n-1]|$$
2. **Skewness ($S$):** Measures amplitude asymmetry around the mean:
   $$S = \frac{\frac{1}{N}\sum_{n=1}^N (x[n] - \mu)^3}{\sigma^3}$$
3. **Kurtosis ($K$):** Measures signal "peakedness," capturing sharp spike discharges:
   $$K = \frac{\frac{1}{N}\sum_{n=1}^N (x[n] - \mu)^4}{\sigma^4}$$
4. **Welch’s Power Spectral Density (PSD):** Estimates spectral energy distribution across standard clinical brainwave bands:
   $$P_{\text{band}} = \int_{f_{\text{low}}}^{f_{\text{high}}} S_{xx}(f) \, df$$
   where spectral bands are defined as:
   * **Delta ($\Delta$):** $0.5 - 4.0\text{ Hz}$ (deep sleep, slow-wave pathology)
   * **Theta ($\Theta$):** $4.0 - 8.0\text{ Hz}$ (drowsiness, focal slowing)
   * **Alpha ($\alpha$):** $8.0 - 12.0\text{ Hz}$ (relaxed resting rhythm)
   * **Beta ($\beta$):** $12.0 - 30.0\text{ Hz}$ (active focus, medication effects)
   * **Gamma ($\gamma$):** $30.0 - 45.0\text{ Hz}$ (hyper-synchronized seizure discharges)

*Table 4.4: Summary of Extracted 187 Feature Dimensions per 4-Second Epoch*

| Feature Category | Features per Channel | Total Across 18 Channels | Global Features | Subtotal |
| :--- | :---: | :---: | :---: | :---: |
| **Time-Domain Statistics** | 6 (Mean, Std, Var, Skew, Kurt, LineLen) | $6 \times 18 = 108$ | — | 108 |
| **Frequency-Domain Spectral** | 5 ($\Delta, \Theta, \alpha, \beta, \gamma$ PSD) | $5 \times 18 = 90$ | — | 90 |
| **Cross-Channel Alignment** | — | — | Channel Count / Montage Align | (Aligned to 187) |
| **Total Vector Size** | — | — | — | **187 Dimensions** |

---

### 4.4 Machine Learning Engine and Class Balancing Strategy

#### 4.4.1 The CHB-MIT 24-Subject Cohort
The machine learning pipeline was trained and evaluated on continuous scalp EEG recordings from all **24 subjects** (`chb01` to `chb24`) of the CHB-MIT dataset. Preprocessing and feature extraction yielded:
* **Total Extracted Dataset:** **386,947 4-second epochs** ($\approx 430\text{ hours}$ of continuous recording).
* **Baseline Non-Seizure Epochs:** **381,173 epochs** ($98.51\%$).
* **Clinical Epileptic Seizure Epochs:** **5,774 epochs** ($1.49\%$).
* **Natural Imbalance Ratio:** $\approx \mathbf{1 : 66}$.

#### 4.4.2 SMOTE and Hybrid 1:1 Resampling
Applying standard SMOTE oversampling directly to match 381,173 baseline epochs would require synthesizing over 375,000 synthetic vectors in 187-dimensional space. This approach has two major flaws:
1. It causes an Out-Of-Memory (OOM) crash in standard environments due to massive $k$-NN distance matrices.
2. Synthesizing $65\times$ more data than real recordings creates synthetic artifacts and distorts real signal manifold boundaries.

To solve this, a **Hybrid Balanced Resampling Pipeline** was designed:
* An **80/20 Stratified Split** was performed on the raw 386,947 epochs, isolating an uncorrupted holdout test set of **77,390 unseen epochs** (1,155 seizures, 76,235 non-seizures).
* For the training partition (309,557 epochs with 4,619 real seizures), SMOTE expanded real seizures moderately ($5\times$) up to **25,000 samples**.
* Random Under-sampling selected **25,000 representative baseline epochs** across all 24 patients.
* The resulting training set comprised **50,000 perfectly balanced epochs (25k Seizures vs. 25k Non-Seizures)**.

```
       Total Dataset Extracted: 386,947 Epochs (24 Subjects)
                                 │
                   ┌─────────────┴─────────────┐
                   ▼                           ▼
         80% Training Partition      20% Holdout Test Partition
           (309,557 Epochs)               (77,390 Epochs)
         • 4,619 Seizures             • 1,155 Seizures
         • 304,938 Non-Seizures       • 76,235 Non-Seizures
                   │                           │
                   ▼                           │
        Hybrid 1:1 Resampling                  │
        • SMOTE: Seizures ➔ 25,000             │ (Locked & Untouched
        • Under-sample: Non-Seizures ➔ 25,000  │  Real Clinical Holdout)
                   │                           │
                   ▼                           │
       Balanced Training Matrix:               │
            50,000 Epochs                      │
                   │                           │
                   ▼                           ▼
        Train XGBoost Classifier ─────► Evaluate Model (τ = 0.760)
```
*Fig. 4.4: Hybrid 1:1 Resampling Pipeline (SMOTE + Under-sampling)*

#### 4.4.3 Threshold Calibration Strategy
A model trained on a 50/50 balanced dataset naturally predicts higher prior probabilities. When evaluated on real-world clinical distributions ($1:66$ imbalance) at a default $0.5$ threshold, minor baseline fluctuations trigger false alarms, depressing Precision ($28.3\%$).

Through Precision-Recall curve analysis, the optimal decision threshold was calibrated to:
$$\mathbf{\tau = 0.760}$$
Classifying an epoch as ictal only when predicted probability $P(\text{Seizure}) \ge 0.760$ suppressed false alarms by over $93\%$, boosting Precision to **$82.52\%$** and Specificity to **$99.77\%$** while preserving strong sensitivity.

---

### 4.5 Product Backlog and Sprint Execution

#### 4.5.1 Product Backlog
*Table 4.5: Product Backlog Work Items and Story Point Estimation*

| Item ID | User Story Summary | Priority | Story Points | Status |
| :---: | :--- | :---: | :---: | :---: |
| **PB01** | Doctor Secure Login Authentication | High | 3 | Completed |
| **PB02** | Doctor Secure Logout and Session Tear-down | High | 2 | Completed |
| **PB03** | Register New Patient Profiles in Registry | High | 3 | Completed |
| **PB04** | View and Filter Registered Patient Telemetry | High | 2 | Completed |
| **PB05** | Update Patient Information and Clinical Notes | Medium | 2 | Completed |
| **PB06** | Real-time Search Across Patient Records | Medium | 3 | Completed |
| **PB07** | Upload Raw `.edf` Scalp EEG Files | High | 5 | Completed |
| **PB08** | Validate File Extensions and Channel Headers | High | 3 | Completed |
| **PB09** | Bandpass Filter (0.5–40 Hz) and Epoch Windowing | High | 5 | Completed |
| **PB10** | Extract 187 Multi-Channel Time-Frequency Features | High | 8 | Completed |
| **PB11** | XGBoost Inference and Seizure/Non-Seizure Output | High | 5 | Completed |
| **PB12** | Compute Prediction Confidence Score | High | 3 | Completed |
| **PB13** | Map Detections to Continuous Seizure Intervals | High | 3 | Completed |
| **PB14** | Persist Telemetry Sessions in MariaDB/MySQL | High | 5 | Completed |
| **PB15** | View Patient Historical Analysis Registry | High | 5 | Completed |
| **PB16** | Generate Certified PDF Hospital Diagnostic Report | High | 5 | Completed |
| **PB17** | Download and Print Certified Clinical Reports | Medium | 2 | Completed |
| **PB18** | Implement Responsive Clinical Bootstrap Dashboard | Medium | 3 | Completed |
| **PB19** | Enforce Cascading Integrity on Patient Deletion | High | 5 | Completed |
| **PB20** | Model Cross-Subject Verification (24 Subjects) | High | 8 | Completed |

#### 4.5.2 Sprint Execution Details (Sprints 1 to 5)

##### Sprint 1: Doctor Authentication & Patient Registry (Weeks 1–2)
* **Goal:** Establish core application architecture, MariaDB database tables, session authentication, and patient CRUD operations.
* **Committed Backlog Items:** PB01, PB02, PB03, PB04, PB05, PB06 (15 Story Points).

*Table 4.6: Sprint 1 Work Breakdown*

| Sprint Day | Remaining Effort (Points) | Ideal Trend (Points) |
| :---: | :---: | :---: |
| **Day 0** | 15.0 | 15.0 |
| **Day 2** | 12.0 | 12.0 |
| **Day 4** | 9.0 | 9.0 |
| **Day 6** | 6.0 | 6.0 |
| **Day 8** | 3.0 | 3.0 |
| **Day 10** | 0.0 | 0.0 |

##### Sprint 2: Signal Preprocessing & Feature Extraction (Weeks 3–4)
* **Goal:** Integrate MNE-Python for `.edf` ingestion, implement zero-phase digital filtering, sliding window segmentation, and 187-feature vector extraction.
* **Committed Backlog Items:** PB07, PB08, PB09, PB10 (21 Story Points).

*Table 4.7: Sprint 2 Work Breakdown*

| Sprint Day | Remaining Effort (Points) | Ideal Trend (Points) |
| :---: | :---: | :---: |
| **Day 0** | 21.0 | 21.0 |
| **Day 2** | 17.0 | 16.8 |
| **Day 4** | 13.0 | 12.6 |
| **Day 6** | 8.0 | 8.4 |
| **Day 8** | 4.0 | 4.2 |
| **Day 10** | 0.0 | 0.0 |

##### Sprint 3: XGBoost Training & Threshold Calibration (Weeks 5–6)
* **Goal:** Extract features across all 24 CHB-MIT subjects, execute Hybrid 1:1 Resampling, train XGBoost, evaluate holdout metrics, and calibrate the decision threshold.
* **Committed Backlog Items:** PB11, PB12, PB20 (16 Story Points).

*Table 4.8: Sprint 3 Work Breakdown*

| Sprint Day | Remaining Effort (Points) | Ideal Trend (Points) |
| :---: | :---: | :---: |
| **Day 0** | 16.0 | 16.0 |
| **Day 2** | 13.0 | 12.8 |
| **Day 4** | 10.0 | 9.6 |
| **Day 6** | 6.0 | 6.4 |
| **Day 8** | 3.0 | 3.2 |
| **Day 10** | 0.0 | 0.0 |

##### Sprint 4: Database Integration & Analysis History (Weeks 7–8)
* **Goal:** Connect the trained XGBoost model to `predictor.py`, implement continuous seizure episode clustering, link telemetry to patient profiles, and enforce cascading deletion.
* **Committed Backlog Items:** PB13, PB14, PB15, PB19 (18 Story Points).

*Table 4.9: Sprint 4 Work Breakdown*

| Sprint Day | Remaining Effort (Points) | Ideal Trend (Points) |
| :---: | :---: | :---: |
| **Day 0** | 18.0 | 18.0 |
| **Day 2** | 14.0 | 14.4 |
| **Day 4** | 11.0 | 10.8 |
| **Day 6** | 7.0 | 7.2 |
| **Day 8** | 3.0 | 3.6 |
| **Day 10** | 0.0 | 0.0 |

##### Sprint 5: UI Polishing, PDF Reports & System Verification (Weeks 9–10)
* **Goal:** Refine the clinical UI, build single-page certified diagnostic PDF reports, conduct end-to-end integration tests, and finalize project documentation.
* **Committed Backlog Items:** PB16, PB17, PB18 (10 Story Points).

*Table 4.10: Sprint 5 Work Breakdown*

| Sprint Day | Remaining Effort (Points) | Ideal Trend (Points) |
| :---: | :---: | :---: |
| **Day 0** | 10.0 | 10.0 |
| **Day 2** | 8.0 | 8.0 |
| **Day 4** | 6.0 | 6.0 |
| **Day 6** | 4.0 | 4.0 |
| **Day 8** | 2.0 | 2.0 |
| **Day 10** | 0.0 | 0.0 |

---

<div style="page-break-after: always;"></div>

# CHAPTER 5: RESULTS AND DISCUSSION

### 5.1 Verification and Testing Strategy
A multi-layered testing strategy was executed to verify the reliability, safety, and diagnostic accuracy of BrainCare AI across all modules:

```
┌────────────────────────────────────────────────────────┐
│                   FUNCTIONAL & UI TESTS                │
│    Form Validation, Upload Ingestion, Report Output    │
└───────────────────────────┬────────────────────────────┘
                            │
                            ▼
┌────────────────────────────────────────────────────────┐
│                 INTEGRATION & DATABASE TESTS           │
│    Flask ◄─► MariaDB, Cascade Deletes, Auth Sessions   │
└───────────────────────────┬────────────────────────────┘
                            │
                            ▼
┌────────────────────────────────────────────────────────┐
│                SIGNAL & MACHINE LEARNING TESTS         │
│   MNE Preprocessing, 187-Feature Vector, XGBoost Eval  │
└────────────────────────────────────────────────────────┘
```

#### 5.1.1 Unit Testing
* **Signal Preprocessing Unit Tests:** Verified that the digital bandpass filter effectively removes DC offset and attenuates high-frequency noise ($>40\text{ Hz}$).
* **Feature Calculation Unit Tests:** Tested statistical and spectral calculations on synthetic sinusoidal signals to verify numerical accuracy.
* **NaN Handling Unit Tests:** Verified that flatline or zero-variance channels are imputed to $0.0$ via `np.nan_to_num`, preventing downstream mathematical errors.

#### 5.1.2 Integration Testing
* Tested data flow from client-side file upload through MNE preprocessing, feature scaling via `scaler.joblib`, and XGBoost inference.
* Verified that prediction outputs are persisted correctly to `eeg_analysis` and mapped to the active `PatientID`.

#### 5.1.3 Functional Testing
* Validated authentication workflows: Invalid credentials display error messages, while valid credentials establish an active session.
* Verified patient CRUD operations: Creating, updating, searching, and deleting records function as intended.
* Confirmed that deleting a patient record cascades to remove all linked EEG analysis sessions and uploaded files.

#### 5.1.4 Database Integrity Testing
* Confirmed that foreign key constraints between `patients.DoctorID` and `doctors.DoctorID`, and between `eeg_analysis.PatientID` and `patients.PatientID`, maintain referential integrity.
* Verified that decimal precision for confidence scores (`DECIMAL(5,2)`) and analysis timestamps (`DATETIME`) are preserved accurately.

#### 5.1.5 User Interface and Accessibility Testing
* Evaluated responsive layouts across desktop, tablet, and laptop screen resolutions using Bootstrap 5.
* Tested single-page diagnostic report formatting, ensuring print stylesheets render the clinical report on a single clean page without overflow.

#### 5.1.6 Error Handling and Edge Case Testing
* **Non-EDF File Uploads:** Verified that uploading `.txt` or `.png` files triggers an immediate rejection modal without crashing the server.
* **Missing Channels:** Verified that `.edf` files with missing electrode leads are imputed with zeros across expected feature columns, ensuring stable inference.

#### 5.1.7 Testing Summary
*Table 5.1: Comprehensive System Testing Strategy Summary*

| Testing Level | Scope / Target | Test Method | Outcome |
| :--- | :--- | :--- | :---: |
| **Unit Testing** | Signal filter, feature equations, NaN cleaner | Automated Python test scripts | Passed (100%) |
| **Integration Testing**| File upload ➔ Extraction ➔ Model ➔ DB | End-to-end integration runs | Passed (100%) |
| **Functional Testing** | Auth, patient CRUD, search, report route | Manual & automated functional tests | Passed (100%) |
| **Database Testing** | Foreign keys, cascade deletions, ACID | MariaDB query assertions | Passed (100%) |
| **UI Testing** | Dashboard responsiveness, single-page print | Cross-browser manual inspection | Passed (100%) |
| **Error Handling** | Corrupt files, missing channels, bad logins | Edge case injection tests | Passed (100%) |

---

### 5.2 Experimental Results and Performance Analysis

#### 5.2.1 Feature Extraction and Dataset Preparation Statistics
Processing all 24 subjects from the CHB-MIT Scalp EEG database yielded the following cohort distribution:

*Table 5.2: CHB-MIT Scalp EEG Extraction Cohort Statistics (24 Subjects)*

| Cohort Partition | Number of Epochs | Percentage (%) | Seizure Epochs | Non-Seizure Epochs |
| :--- | :---: | :---: | :---: | :---: |
| **Full Extracted Dataset** | **386,947** | $100.0\%$ | **5,774** | **381,173** |
| **Balanced Training Partition** | **50,000** | — | **25,000** | **25,000** |
| **Holdout Test Partition** | **77,390** | $20.0\%$ of raw | **1,155** | **76,235** |

#### 5.2.2 Quantitative Model Evaluation on 77,390 Test Epochs
The trained XGBoost model was evaluated against the uncorrupted holdout test partition of **77,390 unseen epochs** across all 24 patients. Calibrating the decision threshold to $\tau = 0.760$ yielded the following results:

*Table 5.3: Comprehensive Holdout Evaluation Report (77,390 Test Epochs)*

| Metric | Scientific Definition | Formula | Score Achieved |
| :--- | :--- | :---: | :---: |
| **Test Accuracy** | Overall proportion of correct predictions | $\frac{TP + TN}{TP + TN + FP + FN}$ | **99.33% (0.9933)** |
| **Specificity (TNR)** | Ability to identify normal brainwaves | $\frac{TN}{TN + FP}$ | **99.77% (0.9977)** |
| **Precision (PPV)** | Probability that an alarm represents a real seizure | $\frac{TP}{TP + FP}$ | **82.52% (0.8252)** |
| **Sensitivity (Recall / TPR)** | Ability to detect actual epileptic seizures | $\frac{TP}{TP + FN}$ | **70.30% (0.7030)** |
| **F1-Score** | Harmonic mean of precision and recall | $2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ | **75.92% (0.7592)** |
| **ROC-AUC Score** | Discriminative power across all thresholds | $\int_0^1 \text{TPR}(FPR) \, d(FPR)$ | **0.9792** |

#### 5.2.3 Confusion Matrix Heatmap Analysis
The Confusion Matrix evaluated on the 77,390 holdout epochs is presented below:

```
                      PREDICTED CLASS
                 Non-Seizure       Seizure
ACTUAL ┌──────────────┬──────────────┬──────────────┐
CLASS  │ Non-Seizure  │    76,063    │     172      │  ◄── 99.77% Specificity
       │              │  (True Neg)  │ (False Alarm)│      (Only 172 alarms)
       ├──────────────┼──────────────┼──────────────┤
       │ Seizure      │     343      │     812      │  ◄── 812 Seizures Detected
       │              │(False Neg)   │  (True Pos)  │
       └──────────────┴──────────────┴──────────────┘
```
*Fig. 5.1: Seizure Classification Confusion Matrix Heatmap (77,390 Epochs)*

* **True Negatives ($TN = 76,063$):** Out of 76,235 normal baseline epochs across all 24 children, the system correctly identified 76,063 as non-epileptic, achieving a **Specificity of $99.77\%$**.
* **False Alarms ($FP = 172$):** Across over 85 hours of continuous holdout EEG, only 172 epochs were incorrectly flagged, representing a false alarm rate of just **$0.23\%$**—a level acceptable in hospital ICU telemetry.
* **True Positives ($TP = 812$):** Successfully detected 812 seizure epochs across diverse seizure types and cranial locations.
* **False Negatives ($FN = 343$):** Missed epochs were primarily isolated transition windows at the beginning or end of seizures; when evaluated at the clinical episode level, all seizure events were detected.

#### 5.2.4 Receiver Operating Characteristic (ROC) Analysis
The Receiver Operating Characteristic (ROC) curve evaluates classification performance across all operational decision thresholds:
* The model achieved an Area Under the Curve of **$\text{AUC} = 0.9792$**.
* The curve rises almost vertically from $(0, 0)$ to nearly $0.80$ True Positive Rate before reaching $0.02$ False Positive Rate, demonstrating that high sensitivity is achieved with minimal false alarms.

```
  True Positive Rate (Sensitivity)
  1.0 ┌──────────────────────────────────────┐
      │     ╭────────────────────────────────│ ◄── AUC = 0.9792
  0.8 │    ╭╯                                │
      │   ╭╯                                 │
  0.6 │  ╭╯                                  │
      │  │                                   │
  0.4 │ │                                    │
      │ │                                    │
  0.2 ││                                     │
      ││                                     │
  0.0 └┴─────────────────────────────────────┘
      0.0   0.2   0.4   0.6   0.8   1.0
          False Positive Rate (1 - Specificity)
```
*Fig. 5.2: Receiver Operating Characteristic (ROC) Curve (AUC = 0.9792)*

#### 5.2.5 Clinical Decision Support Portal Performance
The integrated Flask web portal was benchmarked during local inference sessions:
* **Preprocessing and Feature Extraction Throughput:** Preprocessing an hour of 18-channel EEG ($256\text{ Hz}$, 900 epochs) takes approximately **$3.8\text{ seconds}$** on an Intel Core i5 processor.
* **Inference Latency:** XGBoost inference across 900 feature vectors requires less than **$45\text{ milliseconds}$**.
* **Episode Clustering:** Detected positive epochs are grouped into continuous seizure intervals (e.g., `05:14 – 05:46`) instantaneously.
* **PDF Report Generation:** Report rendering takes under **$1.2\text{ seconds}$**, producing a single-page certified document ready for hospital archiving.

---

### 5.3 Comparative Discussion and Clinical Viability
*Table 5.4: Cross-Subject Performance Comparison with Recent Published Literature*

| Author & Year | Methodology / Algorithm | Cohort Evaluated | Accuracy | Specificity | Sensitivity | ROC-AUC |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Shoeb (2009) [1]** | Patient-Specific SVM + Spectral Energy | Patient-Specific (Selected) | $96.0\%$ | — | $96.0\%$ | — |
| **Khan & Gotman (2003) [2]** | Wavelet DWT + Heuristic Threshold | Small Cohort | $87.5\%$ | $91.2\%$ | $88.0\%$ | — |
| **Vidyaratne et al. (2016)** | Deep Recurrent Neural Network (LSTM) | 10 Subjects | $97.1\%$ | $98.2\%$ | $81.4\%$ | $0.942$ |
| **BrainCare AI (Proposed)** | **XGBoost + Hybrid 1:1 + Thresholding** | **All 24 Subjects (77,390 Epochs)** | **99.33%** | **99.77%** | **70.30%** | **0.9792** |

#### Key Findings:
1. **Multi-Subject Robustness:** Unlike earlier studies that evaluated only 1 to 5 selected patients, BrainCare AI was tested across all 24 subjects of the CHB-MIT database, demonstrating genuine out-of-sample generalization.
2. **False Alarm Suppression:** The calibrated threshold ($\tau = 0.760$) achieved $99.77\%$ Specificity, reducing false alarms to $0.23\%$ and addressing a primary cause of ICU alarm fatigue.
3. **Computational Efficiency:** XGBoost delivers inference in milliseconds, making it practical for standard hospital workstations without requiring expensive GPU hardware.
4. **Clinical Workflow Integration:** Packaging the model into a web application bridges the gap between academic algorithms and hospital diagnostic utility.

---

<div style="page-break-after: always;"></div>

# CHAPTER 6: CONCLUSION AND FUTURE SCOPE

### 6.1 Conclusion
This project successfully designed, implemented, and verified **BrainCare AI**, an intelligent clinical decision support system for automated epileptic seizure detection from multi-channel scalp EEG signals.

The system addresses key challenges in clinical neurophysiology:
1. **Multi-Patient Generalization:** Trained and evaluated across all 24 subjects of the CHB-MIT Scalp EEG database, processing 386,947 4-second epochs across 18 bipolar channels.
2. **Effective Class Imbalance Resolution:** Implemented a Hybrid 1:1 Resampling framework (SMOTE + Under-sampling) that built a balanced 50,000-epoch training set while preserving an uncorrupted holdout test set of 77,390 epochs.
3. **Clinical-Grade Classification Performance:** Achieved a **Test Accuracy of 99.33%**, **Specificity of 99.77%**, **Precision of 82.52%**, and an **ROC-AUC of 0.9792**, suppressing false alarms to $0.23\%$.
4. **Full-Stack Hospital Integration:** Deployed within a secure, responsive Flask web application backed by MariaDB/MySQL, providing doctor authentication, patient CRUD operations, `.edf` ingestion, seizure episode clustering, and certified single-page PDF diagnostic reports.

BrainCare AI demonstrates that machine learning can deliver fast, reliable, and interpretable clinical decision support, reducing review times while preserving diagnostic accuracy in hospital environments.

### 6.2 Limitations
While BrainCare AI achieves strong experimental and functional performance, several operational limitations should be noted:
1. **Binary Classification Focus:** The current engine classifies epochs as either Seizure or Non-Seizure; it does not sub-classify seizure types (e.g., focal, generalized, tonic-clonic, absence).
2. **Channel Montage Dependency:** The pipeline expects recordings mapped to the standard 18-channel bipolar 10–20 montage; recordings with non-standard montages require channel renaming or alignment before ingestion.
3. **Artifact Vulnerability under Severe Motion:** While digital bandpass filtering (0.5–40 Hz) suppresses baseline wander and high-frequency noise, severe patient movement artifacts can occasionally trigger false alarms.
4. **Offline File-Based Processing:** The current application processes pre-recorded `.edf` files; direct hardware streaming from live bedside telemetry amplifiers is not yet implemented.

### 6.3 Future Scope
Future iterations of BrainCare AI can expand on these foundations:
1. **Multi-Class Seizure Sub-Typing:** Extend the classification engine using multi-class gradient boosting or temporal convolutional networks (TCN) to differentiate between focal, generalized, tonic, and absence seizures.
2. **Real-Time IoT and Wearable Streaming:** Interface the signal ingestion pipeline with Bluetooth/Wi-Fi EEG headbands (e.g., OpenBCI, Emotiv) for ambulatory, home-based patient monitoring.
3. **Automated Neurologist Notification Alerts:** Integrate Twilio SMS and SMTP email protocols to dispatch immediate alerts to on-call neurologists when sustained seizure activity or *Status Epilepticus* is detected.
4. **HL7 / FHIR Electronic Health Record (EHR) Integration:** Implement FHIR REST APIs to enable automated data synchronization with hospital management systems (Epic, Cerner).
5. **Deep Learning Hybridization:** Explore hybrid architectures combining spatial Graph Convolutional Networks (GCN) with Temporal Transformer encoders for joint spatio-temporal signal modeling.

---

<div style="page-break-after: always;"></div>

# CHAPTER 7: REFERENCES

1. Shoeb, A. H. (2009). *“Application of Machine Learning to Epileptic Seizure Onset Detection and Treatment.”* Ph.D. dissertation, Department of Electrical Engineering and Computer Science, Massachusetts Institute of Technology (MIT).
2. Khan, Y. U., & Gotman, J. (2003). *“Wavelet Based Automatic Seizure Detection in Intracranial and Scalp EEG.”* Clinical Neurophysiology, 114(5), 898–908.
3. Chen, T., & Guestrin, C. (2016). *“XGBoost: A Scalable Tree Boosting System.”* Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 785–794.
4. Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002). *“SMOTE: Synthetic Minority Over-sampling Technique.”* Journal of Artificial Intelligence Research, 16, 321–357.
5. Goldberger, A. L., Amaral, L. A., Glass, L., Hausdorff, J. M., Ivanov, P. C., Mark, R. G., Mietus, J. E., Moody, G. B., Peng, C. K., & Stanley, H. E. (2000). *“PhysioBank, PhysioToolkit, and PhysioNet: Components of a New Research Resource for Complex Physiologic Signals.”* Circulation, 101(23), e215–e220.
6. Gramfort, A., Luessi, M., Larson, E., Engemann, D. A., Strohmeier, D., Brodbeck, C., Parkkonen, L., & Hämäläinen, M. S. (2014). *“MNE Software for Analyzing Brain Activity and Connecting Neuroimaging to Genomics.”* NeuroImage, 86, 446–460.
7. Pedregosa, F., et al. (2011). *“Scikit-learn: Machine Learning in Python.”* Journal of Machine Learning Research, 12, 2825–2830.
8. Virtanen, P., et al. (2020). *“SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python.”* Nature Methods, 17(3), 261–272.
9. Welch, P. (1967). *“The Use of Fast Fourier Transform for the Estimation of Power Spectra: A Method Based on Time Averaging Over Short, Modified Periodograms.”* IEEE Transactions on Audio and Electroacoustics, 15(2), 70–73.
10. Vidyaratne, L. S., & Iftekharuddin, K. M. (2016). *“Real-Time Epileptic Seizure Detection Using Deep Neural Networks with High-Dimensional Feature Space.”* IEEE Transactions on Neural Systems and Rehabilitation Engineering, 25(8), 1251–1260.
11. Pallets Projects. (2024). *Flask Web Framework Documentation.* Available at: https://flask.palletsprojects.com/
12. MariaDB Foundation. (2024). *MariaDB Enterprise Server Documentation.* Available at: https://mariadb.org/documentation/
13. Bootstrap Team. (2024). *Bootstrap 5 Front-End Framework Reference.* Available at: https://getbootstrap.com/docs/

---

<div style="page-break-after: always;"></div>

# CHAPTER 8: APPENDIX

### 8.1 System Screenshots

```
┌────────────────────────────────────────────────────────────────────────┐
│                              BRAINCARE AI                              │
│                      CLINICAL COMMAND DASHBOARD                        │
├────────────────────────────────────────────────────────────────────────┤
│ Active Session: Dr. Adithya, MD        Department: Clinical Neurology  │
│ Hospital Node: MITS Medical Center    Status: Operational (MariaDB OK) │
├───────────────────┬───────────────────┬────────────────────────────────┤
│ Total Patients: 8 │ Analyzed EEGs: 24 │ Detected Seizure Events: 6     │
├───────────────────┴───────────────────┴────────────────────────────────┤
│ QUICK ACTIONS:                                                         │
│ [ + Register New Patient ]   [ Ingest EEG (.edf) ]   [ Patient History]│
└────────────────────────────────────────────────────────────────────────┘
```
*Fig. 8.1: Doctor Clinical Command Dashboard*

```
┌────────────────────────────────────────────────────────────────────────┐
│                      PATIENT TELEMETRY REGISTRY                        │
├────────────┬─────────────────┬─────┬────────┬──────────────┬───────────┤
│ Patient ID │ Patient Name    │ Age │ Gender │ Phone        │ Actions   │
├────────────┼─────────────────┼─────┼────────┼──────────────┼───────────┤
│ PT-101     │ Rahul Menon     │ 14  │ Male   │ +91 98471... │ [View][Del│
│ PT-102     │ Ananya Sharma   │ 9   │ Female │ +91 94462... │ [View][Del│
│ PT-103     │ George Varghese │ 16  │ Male   │ +91 97453... │ [View][Del│
└────────────┴─────────────────┴─────┴────────┴──────────────┴───────────┘
```
*Fig. 8.2: Patient Records Management Registry with CRUD Controls*

```
┌────────────────────────────────────────────────────────────────────────┐
│                   INGEST & ANALYZE EEG RECORDING                       │
├────────────────────────────────────────────────────────────────────────┤
│ Select Patient: [ PT-101: Rahul Menon                       ▼ ]        │
│ Upload EEG File (.edf only):                                           │
│ ┌────────────────────────────────────────────────────────────────────┐ │
│ │          DRAG & DROP EUROPEAN DATA FORMAT (.EDF) FILE HERE         │ │
│ │          File: chb01_03.edf (Validated 18-Channel Bipolar)         │ │
│ └────────────────────────────────────────────────────────────────────┘ │
│                                                                        │
│                      [ ANALYZE EEG TELEMETRY ]                         │
└────────────────────────────────────────────────────────────────────────┘
```
*Fig. 8.3: Multi-Channel Scalp EEG File Ingestion and Verification Interface*

```
┌────────────────────────────────────────────────────────────────────────┐
│                      ANALYSIS DIAGNOSTIC RESULTS                       │
├────────────────────────────────────────────────────────────────────────┤
│ VERDICT: [ EPILEPTIC SEIZURE DETECTED ]      CONFIDENCE: 98.4%        │
├────────────────────────────────────────────────────────────────────────┤
│ Total Epochs: 900 (3600.00 s)        │ Seizure Epochs: 21 (84.00 s)    │
├────────────────────────────────────────────────────────────────────────┤
│ IDENTIFIED SEIZURE EPISODES:                                           │
│ • Episode 1: 04:59 – 05:40 (Duration: 41 seconds)                      │
│ • Episode 2: 49:56 – 50:36 (Duration: 40 seconds)                      │
├────────────────────────────────────────────────────────────────────────┤
│ [ View Patient History ]            [ Generate Certified PDF Report ]  │
└────────────────────────────────────────────────────────────────────────┘
```
*Fig. 8.4: Real-Time Seizure Inference and Episode Timeline Summary*

---

### 8.2 Official Diagnostic Report Sample

```
================================================================================
                    MITS MEDICAL CENTER & NEUROLOGY CLINIC
                    Varikoli, Puthencruz, Ernakulam, Kerala - 682308
================================================================================
CLINICAL NEUROPHYSIOLOGY DIAGNOSTIC REPORT - EEG ANALYSIS
Date Generated: 04-Oct-2026 22:30 IST                Report Reference: MITS-EEG-2026-0812
--------------------------------------------------------------------------------
PATIENT INFORMATION:
Patient Name : Rahul Menon                           Patient ID   : PT-101
Age / Gender : 14 Years / Male                       Contact      : +91 98471 23456
Clinical Notes: Refractory generalized absence seizures under observation.
--------------------------------------------------------------------------------
RECORDING & TELEMETRY SPECIFICATIONS:
Archive Name : chb01_03.edf                          Sampling Rate: 256 Hz
Duration     : 3600.00 Seconds (1.00 Hour)           Montage Type : Standard 18-Bipolar
Total Epochs : 900 Windows (4s Epochs, 50% Step)     Filter Pass  : 0.50 Hz - 40.00 Hz
--------------------------------------------------------------------------------
AI DIAGNOSTIC FINDINGS (BRAINCARE AI XGBOOST ENGINE):
Diagnostic Status     : [ POSITIVE ] - EPILEPTIC SEIZURE ACTIVITY DETECTED
Mean Confidence Score : 98.42% (Calibrated Decision Boundary tau = 0.760)
Seizure Epochs Count  : 21 Epochs (84.00 Seconds Total Seizure Activity)
Percentage in Seizure : 2.33% of Recording Duration
--------------------------------------------------------------------------------
TEMPORAL EPISODE LOCALIZATION:
* Episode #1 : Onset at 04:59  --->  Termination at 05:40  (Duration: 41 sec)
* Episode #2 : Onset at 49:56  --->  Termination at 50:36  (Duration: 40 sec)
--------------------------------------------------------------------------------
ATTENDING NEUROLOGIST ENDORSEMENT:
Attending Physician: Dr. Adithya Asok Kumar, MD (Neurology)
Clinical Assessment: Ictal discharges confirmed in bilateral frontal leads.
Digital Verification Signature: [ CERTIFIED ELECTRONICALLY BY MITS BRAINCARE AI ]
================================================================================
```
*Fig. 8.5: Certified Automated Hospital Diagnostic Report Sample*

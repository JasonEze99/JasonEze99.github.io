Jason Ezeokobe | Business Analytics Portfolio
About Me: 
My name is Jason Ezeokobe, and I graduated with a Master's of Science in Health Informatics at Franklin University. I’m interested in healthcare analytics because it brings together data questions and decisions that affect how organizations deliver care. I want to build the skills to take a public dataset, check what it contains, and explain what its results could help a team investigate.
For my capstone, used data from the Centers for Medicare & Medicaid Services to compare acute care hospitals in Indiana, Michigan, Ohio, and Wisconsin. I learned Python and pandas as I worked through the project, from preserving facility IDs during import to checking which hospitals have usable ratings and readmission measures. I chose this project because the same dataset lets me practice preparing data, comparing groups, and communicating the limits of a finding.
My goal for this portfolio was to show how I work through an analysis and explain it to someone who may never open the code. I plan to share figures and a reproducible workflow so readers can trace the reported results back to the source data.
Capstone Story
Business problem. Hospital quality teams need to decide whether readmission performance warrants a closer look when overall CMS ratings are low.
Data preparation. I used Python and pandas to identify 349 acute care hospitals across four states. Of those, 319 had both a valid CMS star rating and usable readmission measure counts.
Preliminary finding. The average share of readmission measures classified as worse than the national benchmark was 26.2% for one-star hospitals and 5.3% for five-star hospitals.
Recommendation. Use the pattern to identify measures for closer review. Readmission measures already contribute to the overall rating, so evaluating a specific improvement would require additional evidence.
Planned Artifacts
Python data preparation script. I plan to include the code that preserves facility IDs, filters hospitals, checks missing ratings, and calculates each hospital’s share of readmission measures classified as worse.
Readmission performance bar chart. I plan to show the average share of measures classified as worse for each star group, with the number of hospitals shown beside each bar.
Data source: CMS Hospital General Information

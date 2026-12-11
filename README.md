# Project1
Computational Methods Project 1

# Team Name: 
The Analysts

# Contributors:
Maddie Mastrosimone & Alyssa Tucker

# Objective and Motivation:
 The dataset chosen was 2025 Disability Compensation Recipient by
Country. We chose this dataset as we felt it would be a good analysis to examine countries and their veteran
program recipients. The dataset contains the FIPS code, country name, state name, total disability compensation recipients, SCD (service-connected disability) ratings from 0-20%, 30-40%, 50-60%, 70-90% and 100%. The dataset also contains the ages of recipients 17-44, 45-64, 65 plus years and gender male or female. The dataset was collected by the National Center for Veterans Analysis and Statistics by estimating results from looking at different sources. These sources include the Department of Veterans Affairs, Office of Information and Technology, USVETS25 data, Veterans Benefits Administration VETSNET FY 2025 compensation data, and Melissa Data (September 2025) geography data. This data was collected to create veteran statistics and analysis. The information that will be useful will be recipient quantities, ages, gender, states, and countries as they will allow us to perform demographic analysis compared to the number of disability recipients.

Question 1a: Does TX or FL have the highest number of recorded female disability recipients?
This question is interesting as we are examining veteran disabilities outside the college scope; analysing
this based on gender will provide us with insight on whether receiving disability compensation is affected by gender. As there are fewer females in the military, it will be interesting to compare the ratio of compensated females to female participants with the male ratio. 

Question 1b: Does TX or FL have the highest number of recorded male disability recipients?
This question is interesting as we are examining veteran disabilities outside the college scope, analysing
this based on gender will provide us with insight on whether receiving disability compensation if affected by gender. As there are more males in the military, it will be interesting to compare the ratio of compensated males to male participants with the female ratio. 

Question 2: Do all US States have higher female disability percentages than male?
This question is interesting as we can examine trends from Texas and Florida and see if this result can be expanded through the US.

Question 3: Do ages 45-64 or 65+ have the highest number of recipients across all countries?
This question is interesting as we are going to compare demographics of compensated veterans to better
understand veteran programs outside of the college scope. By receiving these demographics, we are
going to be able to continue through more research to understand why certain age groups have higher
numbers of compensated individuals than others. 

# Implementation Details:
To answer Question 1, we will use the state and female recipient columns to calculate the total number of
female disability compensation recipients in each state. We will then compare the totals using a bar graph
to identify the state with the highest number of female recipients. We expect to observe differences
between states, with some having substantially higher recipient counts than others.

<img width="270" height="164" alt="image" src="https://github.com/user-attachments/assets/1f725364-10da-4fb0-afbe-4ebf88669670" />

Figure 1. Female disability compensation recipients in Texas and Florida

To answer the other part of Question 1, we will use the state and male recipient columns to calculate the total number of male disability compensation recipients in each state. We will organize the results from highest to lowest and display the five states with the largest totals using a bar graph. We expect states with larger veteran populations to have higher numbers of male disability compensation recipients.

<img width="282" height="172" alt="image" src="https://github.com/user-attachments/assets/0d855d4d-0b33-4f82-81dc-ef587bdd7fcf" />

Figure 2. Male disability compensation recipients in Texas and Florida graph

To answer Question 2, we will devise a null hypothesis; we will combine male and female veteran populations per state and compare it to the veterans that received disability per state to either reject or accept the hypothesis. To do this, we will use the same methods as in question 1.

To answer Question 3, we will use the three age categories provided in the dataset: 17–44, 45–64, and 65
years or older. We will calculate the total number of recipients in each category and create a bar graph to
compare the results. We expect the distribution to vary between age groups, allowing us to identify which
age category contains the largest number of recipients.

<img width="298" height="179" alt="image" src="https://github.com/user-attachments/assets/6322b6f2-46ac-4c58-91cd-896247bcc0ed" />

Figure 3. Disability compensation recipients by age group graph

# Results
Question 1: Texas has larger overall female and male recipient totals than Florida.
At the county level, however, Florida has significantly higher mean female and male
recipient counts. For females, the Welch's t-test result is `t = -2.273` and
`p = 0.0245`; for males, it is `t = -3.247` and `p = 0.00150`. Because the
t-values are negative, Florida's mean counts are higher than Texas's. Because both
p-values are below 0.05, these differences are statistically significant.

Question 2: All US states do not have higher female recipient percentages than male.
A paired state-level one-sided t-test tests H0: the mean female-minus-male
percentage is less than or equal to 0, versus Ha: it is greater than 0. The result
is `t = -1.560` and `p = 0.937`, so we fail to reject H0. This test evaluates the
average difference across states; the direct all-state comparison still shows that
female percentages are not higher in every state.

Question 3: Ages 65 and older have more recipients than those ages 45-64. A paired
county-level t-test gives `t = -7.697` and `p = 1.88 x 10^-14`. The negative
t-value shows the 45-64 mean is lower than the 65+ mean. Because the p-value is
below 0.05, the difference is statistically significant.

# Conclusions
Texas has larger overall female and male recipient totals than Florida because it has
more counties in the dataset. At the county level, Florida's mean recipient counts
are significantly higher for both sexes. This distinction means the total-count
comparison and the county-level significance test answer different questions.
However, we found that this trend is not the same through the US, with a majority of states having higher male disability to population percentage than female. Meaning that a higher percentage of male veterans receive disability than female. We can also conclude from our results that veterans aged 65+ receive more Disability Compensation than those aged 45-64, and the paired county-level difference is statistically significant.

# Actions to be completed
Read CSV File
Identify different columns and rows
Compare female Texas and Florida recipients
Compare male Texas and Florida recipients
Find the answer to question 1
Create null Hypothesis
Compare results
Accept or reject null hypothesis
Find the answer to question 2
Compare ages 45-64 and 65+ recipients
Find the answer to question 3

# References
James Madison University, “Sub-Task Assignment Materials,” Canvas course file, 2026. [Online]. Available: https://canvas.jmu.edu/courses/2193471/files/197991081?wrap=1 . [Accessed: Oct. 30, 2026].

JMU Engineering, “ENGR315-fa2026-student,” GitHub repository, James Madison University, Fall 2026. [Online]. Available: https://github.com/JMU-Engineering/ENGR315-fa2026-student . [Accessed: Oct. 30, 2026].

U.S. Department of Veterans Affairs, “FY 2025 Disability Compensation Recipients by County,” Data.gov, May 13, 2026. [Online]. Available: https://catalog.data.gov/dataset/fy-2025-disability-compensation-recipients-by-county . [Accessed: Oct. 30, 2026].

U.S. Department of Veterans Affairs. (n.d.). Veteran population. National Center for Veterans Analysis and Statistics. https://www.va.gov/vetdata/Veteran_Population.asp . [Accessed: Oct. 30, 2026].


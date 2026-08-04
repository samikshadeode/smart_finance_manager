# FiscalFlow:Smart finance manager
#### Video Demo:[  https://www.youtube.com/watch?v=V2miRB4wb-s]
#### Description:
# FiscalFlow: Smart Finance Manager

## Description

FiscalFlow is a smart personal finance manager designed not only to help users track their income and expenses but also to provide smart insights into their spending habits .
While going through project ideas for cs50 I noticed that there were several projects that created efficient fiannce trackers for day to day use,but one thing that i fel was missing was how the user could improve their spening habits.
I wanted to design an application that not only kept track but also provided analysis for user to go through their spending behaviour.
Using flask as the framework beacuse of the simplicity of the syntax.That allowed me to focus more amount of time on improving the features instead of spending time figuring out the technicalities of backend.
Inside the main project folder I created a file main.
The entire code was written in Python.
Initially,I created a basic login and regsitering system for new users using sessions.
For keeping track of the suernames and passwords I used SQL and used the same logic used in the Flask pset 9 Finance.
Then the user is displayed the homepage dashboard displaying all the features.
I created the homepage using html and used some features from bootstrap for creating the navgiation ars and menu.
For creating the logo I used some CSS.


The application allows users to:
 Record  daily transactions,set financial goals and create separate savings funds for each goal,track savings progress through  progress bars,view transactions made on a particular date or between any two dates,detect unusual spending patterns and identify  subscription leaks,analyze the most profitable window,receive suggestions for optimal budget allocation across different expense categories and alert use for spikes in spending.
Backend: Flask,Python
Database: SQL
UI :HTML,CSS,JavaScript, Bootstrap

I have used SQL for:
User transaction history
Savings goals and progress
Budget allocations across categories

Whenever a user requests transactions for a specific date or a date range, the required records are fetched  using SQL queries.

Then i created another sub folder in the project folder called templates.
Templates consists of all the html files for each feature.

I have made extensive use of several data structures and algorithms for the features:
 Maximum Profit Streak–Kadane's Algorithm
To determine the most profitable period, FiscalFlow uses Kadane's Algorithm, which efficiently finds the maximum sum subarray in an array.For this I created a seperate hash map which consists of transactions and the dates they were made on as key value pairs.I store the incomes as positive and expenses as negative.I store this data in an array and sort that array according to dates.
then i apply the kadanes algorithm to find maximum profitable window which is similart to finding max sum subarray in an array.

 Unusual Spending Detection –Sliding Window
Weekly expenses are compared with the average expense of the previous three weeks.sliding window algorithm is used to continuously update these comparisons and detect spikes in expenditure.
Instead of going through sql table and calculating sum of expenses for each week and comparing with the previous three weeks ,I used a more efficient approach.
Sliding window greatly reduces runtime.


 Optimal Budget Allocation – Greedy(knapsck)
Users provide their total budget and assign importance factor to different expense categories. FiscalFlow uses a greedy allocation strategy  like the Knapsack problem to distribute the budget optimally according to category importance.
I calculate the ratio of budget to the importance for that category for each expense category.
Then I store the total budget available for spending in a variable.
According to highest budget/importance ratio I go on assigning budget to each category until the total budget runs out and display that allocation in form of a table.

Subscription Leak Detection – Hash Maps
I created a tuple which stores all the information like category of expense,amount spent,day of the month it wa spent on.I used this tuple as the key in my hash map.
Then I iterate through all the transactions and every time I encounter a similar expense I increment the count for that key.
then whichever exxpense has a count greater than 3 ,i count that as a recurring expense and possibly a subscription leak and alert the user.

 Highest Expenses Tracking – Heaps
Heap structure is used to efficiently identify the highest expenses within a given period.

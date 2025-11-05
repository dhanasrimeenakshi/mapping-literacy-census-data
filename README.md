🧠 Literacy Rate Analysis using Hadoop (MapReduce)
📌 Overview

This project analyzes literacy rates across Indian states using Hadoop MapReduce.
The program reads a dataset containing state-wise literacy data and processes it to generate summarized results, helping understand literacy trends in India.

🎯 Objective

To implement a MapReduce program that:

Processes literacy data from different Indian states.

Computes and outputs relevant insights (like average literacy rate).

Demonstrates Hadoop data processing in a distributed environment.

🗂️ Project Structure
literacy_project/
│
├── mapper.py        # Mapper script - processes each input record
├── reducer.py       # Reducer script - aggregates the mapper output
├── input.txt        # Sample input data file (state-wise literacy data)
├── literacy_output/ # Directory containing Hadoop output files
└── literacy_project.zip  # Zipped folder for transfer or upload

💾 Input Format

Each line of input.txt contains:

StateName,TotalPopulation,LiteratePopulation


Example:

Andhra Pradesh,49386799,34674914
Tamil Nadu,72147030,55142402
Kerala,33406061,30903880
Karnataka,61095297,43858029

⚙️ How It Works
🧩 Mapper (mapper.py)

Reads each line from the input file.

Splits the line into state name and literacy percentage.

Emits key-value pairs:

StateName    LiteracyRate

🔁 Reducer (reducer.py)

Groups all literacy rates by state.

Calculates the average literacy rate for each state.

Outputs the result as:

StateName    AverageLiteracyRate

🚀 Execution Steps
1️⃣ Copy dataset to HDFS
hadoop fs -mkdir /user/cloudera/literacy_input
hadoop fs -put ~/Desktop/input.txt /user/cloudera/literacy_input

2️⃣ Run MapReduce job
hadoop jar /usr/lib/hadoop-mapreduce/hadoop-streaming.jar \
  -input /user/cloudera/literacy_input \
  -output /user/cloudera/literacy_output \
  -mapper mapper.py \
  -reducer reducer.py

3️⃣ View Output
hadoop fs -cat /user/cloudera/literacy_output/part-00000

4️⃣ Copy Output to Local
hadoop fs -get /user/cloudera/literacy_output ~/Desktop/literacy_output

📊 Visualization

After obtaining the results, you can use Python (Matplotlib / Pandas) or Excel to plot bar charts showing literacy rates per state.

🧰 Tools & Technologies

Hadoop (MapReduce)

Python (for Mapper and Reducer)

Cloudera VM

HDFS

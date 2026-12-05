Partition Problem Comparison
CSC 2400: Design of Algorithms
Fenil Patel, Anas Humaidi, Asa Sparks, Gabe Redferin​
Project Overview
Our project compares brute force, a genetic algorithm, and dynamic programming for the Partition Problem.

The input is a list of positive whole numbers. The goal is to divide them into two groups so the difference between their sums is as small as possible. Each number must appear in exactly one group. The groups can have different numbers of items.

The output includes both groups, their sums, and the difference. A difference of 0 is best, but some inputs cannot be divided equally. This problem can represent balancing tasks between two workers or processors.

**Algorithms**
Brute Force
Each number has two choices: Group 1 or Group 2. Our program checks assignments and keeps the groups with the smallest difference. It stops early if it finds a difference of 0.

There are up to 2^n assignments for n numbers. Since each assignment processes all numbers, the worst-case time complexity is O(n * 2^n). The current implementation accepts 1 to 22 positive integers to limit runtime.


Genetic Algorithm
Our Genetic Algorithm splits the groups randomly into a population of size equal to the element count, then repeatedly finds the best datasets in the current gen and mutates them until either 500 generations have passed or any exact partition has been found.

The minimum runtime is equal to the size of the dataset being run, and the maximum time is equal to the time it takes to run 500 generations, effectively O(n^3). However, the exact range is not always found. The current iteration accepts any number of inputs because its max runtime is polynomial.

Dynamic Programming
Our dynamic programming algorithm tracks possible subset sums up to half of the total sum. It selects the closest possible sum to minimize the difference between the two groups and guarantees an optimal solution.

The worst-case time complexity is O(n × S), and the space complexity is O(S), where n is the number of elements and S is the total sum. The implementation uses a dictionary to store reachable sums instead of a large array.

Current Results and Comparison Plan
All algorithms were run on an MSI Windows 11 machine, with an Intel(R) Core(TM) Ultra 9 185H processor and 32 GB RAM.  We tested the algorithms with 6 different tests. 4 of them were testing input size while the other 2 were testing larger numerical magnitudes. For each test, we had 3 different sets for a total of 18 data set. The brute force and dynamic algorithms were run 3 times per data set, while the genetic algorithm was run 30 times per data set to get an average. For each trial, we recorded the best partitions, their sums, the difference of said sums, how many partitions were checked(brute force and dynamic), generations(genetic), and runtime in milliseconds.

Requirements
- Python 3 for the current brute-force solver and test script.
- No external Python packages are required for these files.
Run the following commands from the project's main folder, where README.md is located.

References
- Mertens, S. (2003). The easiest hard problem: Number partitioning. arXiv.
- Whitley, D. (1994). A genetic algorithm tutorial. Statistics and Computing, 4, 65–85. https://doi.org/10.1007/BF00175354.
- Erickson, J. (2019). Algorithms, Chapter 3: Dynamic programming, including subset sum. Free textbook.
  
Generative AI Statement
We used ChatGPT by OpenAI to help explain the problem and algorithms, write automated testing script. The testing script was mostly created with AI assistance to reduce repetitive work. Fenil ran the brute-force experiments on his Mac to collect the saved results. Each team member is responsible for understanding and explaining the code they submit. This statement will be updated if AI is used for additional parts of the project.

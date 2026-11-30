# Discrete Project

Email Network Motifs

CS1005 Discrete Structures, Fall 2026, Section A. Members: Person 1 (, ), Person 2 (Tallal Khurram, 25i-3023 ), Person 3 (, ), Person 4 (Shayaan Aamir, 24i-0008). The group's roll numbers are 25I-3023, 25K-3092, 24I-0008 and 25I-0976.

What this project does

The project looks at emails between people in two departments. It finds which shapes of 3 people show up more often than chance (these are called motifs), and uses them to compare how the two departments talk to each other.

Group number R and settings

R is the sum of the last 4 digits of each roll number: 3023 + 3092 + 8 + 976 = 7099. The pair number is 7099 mod 190 = 69, which is (3, 19), so Department A is number 3 and Department B is number 19 in the top 20 list. Random networks = 20 + (7099 mod 31) = 20. Swap attempts = (5 + (7099 mod 6)) times the number of edges = 6 times the number of edges. Random seed = 7099.

How to run

Install with python -m pip install -r requirements.txt, then run python main.py. All output goes into the results folder. Run the tests with python test_triad_classification.py, python test_triad_counting.py and python test_randomization_stats.py.

Project files

main.py loads the data, picks the departments and runs everything (Person 1). triad_classification.py finds the class of 3 people (Person 2). triad_counting.py counts the 13 classes (Person 3). randomization_stats.py makes random networks and Z-scores (Person 4). The three test files check each part. The data folder has the two SNAP data files, and the results folder has all the output files.

Person 2: Triad classification

Person 2 owns triad_classification.py and test_triad_classification.py. A triad is a group of 3 people, an arrow means one person emailed another, and a class is one of the 13 shapes, numbered 1 to 13. getCode turns the arrows between 3 people into one number called the code. triad_class tries all 6 orders of the 3 people, keeps the smallest code and gives back the class. The project gave the name triad_class(a, b, c); Person 2 added one more input, edges, because the function needs it to see the arrows.

How it works: there are 6 possible arrows, each with a value. 0 to 1 is worth 1, 0 to 2 is worth 2, 1 to 0 is worth 4, 1 to 2 is worth 8, 2 to 0 is worth 16 and 2 to 1 is worth 32. Adding the values of the arrows that exist gives a code from 0 to 63. The same shape gives different codes when the people are named in a different order, so the function tries all 6 orders and keeps the smallest. The 64 codes fall into 16 groups, and 13 of them are connected; these 13 are the classes. Codes 3, 6, 7, 10, 11, 15, 21, 23, 25, 27, 30, 31 and 63 are classes 1 to 13 in that order. Any other code means the 3 people are not connected, and the function gives an error.

Hand example: the people are a, b and c, and the arrows are b to a, a to c and c to b (a circle). In order a, b, c the arrows are 1 to 0, 0 to 2 and 2 to 1, so the code is 4 + 2 + 32 = 38. In order a, c, b the arrows are 2 to 0, 0 to 1 and 1 to 2, so the code is 16 + 1 + 8 = 25. The other 4 orders also give 38 or 25. The smallest code is 25, which is class 9, the circle.

Tests: they check that simple shapes and all 13 codes give the right class, that the order of the people does not matter, that arrows outside the 3 people are ignored, that wrong input gives an error, and that the 64 codes really become 16 groups with 13 connected. The test file also prints the hand example. Person 3 uses this code by calling triad_class(a, b, c, edges), where edges is a set of (sender, receiver) pairs.

Person 4: Random networks and Z-scores (tasks T5, T6)

Person 4 owns randomization_stats.py and test_randomization_stats.py. Some shapes show up a lot just because some people send many emails, so the real counts are compared with random networks where every person sends and gets the same number of emails. A class that shows up much more than in the random networks is a motif.

Functions: randomize(edges, attempts, seed) mixes the edges with swaps (the project gave this name). checkDegrees checks that every person still sends and gets the same number of emails. randomCounts makes the random networks and counts their classes. meanStd gives the average and population standard deviation. zScore gives the Z-score. getLabel says motif, anti-motif or nothing. analyzeDept does all of this for one department. showTable prints the results and saveTable saves them.

How a swap works: pick two edges at random, a to b and c to d, and change them to a to d and c to b. The swap is skipped if a = d, c = b, or a to d or c to b already exists, but a skipped swap still counts as an attempt. Every random network starts again from the real graph. After a swap, a and c still send one email each, and b and d still get one email each, so every person's numbers stay the same. This matters because the Z-score then shows how emails are arranged, not how many emails people send.

Z-score: for each class, take the counts from all random networks and find the average and population standard deviation. Z = (real count - average) / standard deviation, and Z is 0 if the standard deviation is 0. Z above 2 means motif and Z below -2 means anti-motif.

Tests: they check that degrees stay the same, that the graph changes but the original list does not, that the same seed gives the same result, that swaps are skipped when the new edge already exists, that the average, standard deviation, Z-score and labels are right, and that a planted pattern is found as a motif. This part needs countTriads from Person 3.

Contributions

Person 1 wrote main.py: data loading, cleaning, department ranking, pair choice, subgraphs, saving files, the bar chart and the comparison text, and joined everyone's code together. Person 2 wrote triad_classification.py and test_triad_classification.py, and did the hand example. Person 3 wrote triad_counting.py and test_triad_counting.py, and made sure every connected group is counted exactly once. Person 4 wrote randomization_stats.py and test_randomization_stats.py: the edge swaps, the degree check and the Z-scores.
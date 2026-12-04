# In-Place Array Reversal Algorithm

**Version 1.1 — Technical and Editorial Revision (December 2026)**

## Overview

This project demonstrates an in-place order reversal algorithm
implemented in Java. The algorithm takes an array of integers
as input and reverses the order of its elements without
allocating a second array.

Originally developed in 2016, this project explores:

- Algorithm design and implementation
- Computational complexity
- Memory efficiency
- Empirical performance analysis

## Algorithm Prototype in Java

The following implementation preserves my original 2016 Java
code, including the original variable names and comments.

```java
/**
 * Jill Headen
 * Design and Analysis of Algorithms
 * CS627-1601B-01 Design and Analysis of Algorithms
 * IP1 -
 **/

package test;

public class swapArray {

    public static void main(String[] args) {

        /*Overview: Part One
         * Create arrays, fill them with ints by using a loop
         * Display the original array
         * Reverse the array
         * Display the reversed array
         */

        //create an array with 10 elements
        int[] jillArray = {1,2,3,4,5,6,7,8,9,10};

        //tell the user what's up
        System.out.print("\n\nHere is the original array: ");

        // Display that array today... yay!
        for (int i=0; i < jillArray.length; i++){
            System.out.print(jillArray[i] + " ");
        }// end for()

        //swap the array in-place
        // HERE IS THE ALGORITHM!

        int len = jillArray.length;

        for (int j = 0; j < len / 2; j++)
        {
            int temp = jillArray[j];
            jillArray[j] = jillArray[len - j - 1];
            jillArray[len - j - 1] = temp;
        }

        //tell the user what's happening
        System.out.print("\n\nHere is the reversed array: ");

        // Display the reversed array...
        for (int i=0; i < jillArray.length; i++){
            System.out.print(jillArray[i] + " ");
        }// end for()

    } // end main()
}// end class
```

## How the Algorithm Works

The algorithm exchanges elements at opposite ends of the
array, progressing toward the midpoint.

For each iteration:

1. Store the current element in a temporary variable.
2. Replace the current element with the corresponding
   element from the opposite end of the array.
3. Assign the stored value to the opposite element.

The algorithm terminates at the midpoint. If the array
contains an odd number of elements, the middle element
remains unchanged.

### Expected Output

```text
Here is the original array: 1 2 3 4 5 6 7 8 9 10

Here is the reversed array: 10 9 8 7 6 5 4 3 2 1
```

## Worst-Case Time and Space Complexity

The core reversal algorithm is:

```java
int len = jillArray.length;

for (int j = 0; j < len / 2; j++)
{
    int temp = jillArray[j];
    jillArray[j] = jillArray[len - j - 1];
    jillArray[len - j - 1] = temp;
}
```

### Time Complexity

Time complexity describes how the computational work
required by an algorithm grows relative to the size
of its input.

Let n represent the number of elements in the array.

| Operation | Frequency |
| --- | --- |
| Retrieve array length | Once |
| Initialize loop counter | Once |
| Evaluate loop condition | floor(n/2) + 1 |
| Store temporary value | floor(n/2) |
| Assign first element | floor(n/2) |
| Assign second element | floor(n/2) |
| Increment loop counter | floor(n/2) |

Each operation requires constant time. The number of
iterations increases linearly with the size of the array.

Therefore, the time complexity is **O(n)**.

The original analysis incorrectly described the loop as
executing n times. It actually executes floor(n/2) times.
This correction does not change the asymptotic complexity.

### Space Complexity

Space complexity describes how memory requirements grow
relative to input size.

It is useful to distinguish between total space and
auxiliary space.

- **Total space:** Includes storage for the input array.
- **Auxiliary space:** Additional memory required by the
  algorithm, excluding the input array.

| Component | Memory requirement |
| --- | --- |
| Input array | n integers |
| Array length | 1 integer |
| Loop counter | 1 integer |
| Temporary variable | 1 integer |
| Element assignments | No additional array storage |

The total space complexity is **O(n)**.

The auxiliary space complexity is **O(1)** because the
algorithm requires only a constant amount of additional
memory regardless of the size of the input array.

This is what makes the algorithm an in-place reversal.

## Empirical Performance Analysis

For the original runtime analysis, I found an example
of a timer in the O'Reilly Java Cookbook on page 776
and modified it for this experiment.

The following code preserves my original timing
implementation.

```java
//Create a variable to hold the different values of n
int n = 1500;

//create an array with n elements
int [] array_N = new int[n];

for (int i = 0 ; i < array_N.length ; i++){
    array_N[i] = i+1;
}

//START THE TIMER
long start3 = System.nanoTime();

//swap array of 1500 in-place
int len3 = array_N.length;
for (int k = 0; k < len3 / 2; k++)
{
    int temp3 = array_N[k];
    array_N[k] = array_N[len3 - k - 1];
    array_N[len3 - k - 1] = temp3;
}

//STOP THE TIMER
long stop3 = System.nanoTime();

//compute run time
float runTime3 = ((stop3 - start3) / 1000.00f);

System.out.println("Time: " + runTime3);
```

### Measurement Units

The Java `System.nanoTime()` method provides a
high-resolution time source in nanoseconds.

The original implementation divides the elapsed
nanoseconds by 1,000, converting the result to
microseconds.

The original report incorrectly labeled these
measurements as nanoseconds. The units have been
corrected in this revision without altering the
recorded numerical values.

### Experimental Results

In the original experiment, I ran the program five
times for each input size and calculated the average
execution time.

| Array size (n) | Trial 1 | Trial 2 | Trial 3 | Trial 4 | Trial 5 | Average |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 500 | 14.489 | 15.094 | 15.697 | 23.456 | 25.357 | 18.8186 |
| 1500 | 42.866 | 43.469 | 44.074 | 67.620 | 76.676 | 54.9410 |
| 2500 | 70.035 | 71.242 | 87.544 | 115.920 | 122.561 | 93.4604 |

All measurements are expressed in microseconds (µs).

### Measurement Variability

The original report used the term deviation to
describe the difference between the highest and
lowest recorded measurements.

The more precise statistical term is range.

| Array size (n) | Range (µs) |
| ---: | ---: |
| 500 | 10.868 |
| 1500 | 33.810 |
| 2500 | 52.526 |

### Interpretation and Limitations

The historical results show an increase in average
execution time as the input size increases. This
observation is consistent with the theoretical
O(n) time complexity.

However, this experiment is illustrative rather
than a rigorous performance benchmark.

Potential influences include:

- Java Virtual Machine (JVM) warm-up
- Just-in-time (JIT) compilation
- System resource utilization
- Timing measurement overhead
- Limited sample size

A future revision could introduce a more controlled
benchmarking methodology and additional test cases.

The original experiment has not been repeated as
part of version 1.1.

## Technical and Editorial Review

This revision addresses several issues identified
during a review of the original academic material.

| Original analysis | Revised analysis |
| --- | --- |
| Loop executes n times | Loop executes floor(n/2) times |
| Space complexity expressed as O(n) | Distinguishes O(n) total space from O(1) auxiliary space |
| Runtime labeled as nanoseconds | Runtime correctly labeled as microseconds |
| Measurement variability called deviation | Measurement variability identified as range |
| Empirical results presented without substantial qualification | Experimental limitations explicitly documented |

The original implementation and recorded numerical
measurements have been preserved.

## Use of Generative AI

Version 1.0 represents my original academic work
from 2016, independently researched, written,
coded, and tested without generative AI assistance.

For version 1.1, I collaborated with OpenAI's
ChatGPT (I call him Gary) to review the original material, identify
technical inaccuracies, improve the organization,
and refine the presentation for a contemporary
developer audience.

The original implementation, research, and
experimental data remain my own work.

This revision demonstrates how generative AI can
support the maintenance and improvement of existing
technical documentation while preserving the
provenance of the source material.

The author retains responsibility for reviewing
and approving all proposed changes.

## References

Darwin, I.F. (2014). *Java cookbook: third edition.*
Sebastopol, CA: O'Reilly Media.

Goodrich M.T. and Tamassia R. (2015).
*Algorithm design and applications.* Hoboken, NJ: Wiley.

## Version History

| Version | Date | Description |
| --- | --- | --- |
| 1.0 | December 2026 | Original 2016 academic implementation and analysis, presented in Markdown without technical corrections. |
| 1.1 | December 2026 | AI-assisted technical and editorial revision. Corrected complexity analysis, measurement units, and statistical terminology. Preserved original implementation and experimental data. |

## Academic Context

- Course: CS627 — Design and Analysis of Algorithms
- Institution: Colorado Technical University
- Degree: Master of Science in Computer Science
- Concentration: Software Engineering
- Original project: 2016
- Course grade: A

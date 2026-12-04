# In-Place Array Reversal Algorithm

**Version 1.0 — Original Academic Writing (2016)**

> This writing sample preserves the original implementation
> and analysis from my graduate coursework. Technical corrections
> and editorial improvements will be documented in subsequent
> versions.

## Algorithm Prototype in Java

This is a simple prototype version of an in-place order reversal
algorithm implemented in Java. This algorithm will take as an
input an array of integers and will reverse the order of the
elements in the array, in place (essentially using only the
memory in the array).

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

## Analyze Worst-Case Time Complexity and Space Complexity

Here is my analysis of the time complexity and space complexity
of my algorithm in the worst case.

The algorithm is:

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

Time Complexity: the number of steps for each line of code,
and the total lines executed as a mathematical expression
where n is the size of the input array. I followed the
example of how to calculate this according to the Algorithm
Analysis chapter of the textbook: Algorithm Design and
Applications.

| Algorithm code | Time complexity calculations for each line |
| --- | --- |
| `int len = jillArray.length;` | The length of the array is calculated (Constant = 1) |
| `for (int j = 0; j < len / 2; j++){` | FOR loop – runs n times |
| `int temp = jillArray[j];` | A temporary integer is created to hold an element of the array. This will happen once for every iteration, making it another Constant (1). |
| `jillArray[j] = jillArray[len - j - 1];` | Value is assigned (C = 1) |
| `jillArray[len - j - 1] = temp;` | Value is assigned (C = 1) |

Total:

- (1 + 1 + 1) * (n)
- = 3(n)
- = O(n)

### Space Complexity

Space complexity: an expression of the number of memory
locations and components that are required for the algorithm
in the worst case.

| Algorithm code | Space complexity calculations for each line |
| --- | --- |
| `int[] jillArray = {1,2,3,4,5,6,7,8,9,10};` | n ints |
| `int len = jillArray.length;` | 1 int |
| `for (int j = 0; j < len / 2; j++){` | 1 int |
| `int temp = jillArray[j];` | 1 int |
| `jillArray[j] = jillArray[len - j - 1];` | 0 |
| `jillArray[len - j - 1] = temp;` | 0 |

Total: O(n)

## Find and Plot True Runtime of Various Sizes of n

For the analysis of the runtime of my algorithm, I found an
example of a timer in the O'Reilly Java Cookbook on page 776
and modified it quite a bit. The author, Ian Darwin, also
got a range of values for his timing tests, so I did not
worry too much about getting different values when I ran
the program and timed it.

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

### Sizes of n

When I ran the program more than once, I got different timer
values for each value of n.

So, I ran the program 5 times and calculated and plotted
the average time for each value of n.

For n = 500, there was a consistent deviation of 10.868
nanoseconds. For n=1500, the deviation was 33.81 nanoseconds.
For n = 2500, the deviation was 52.526 nanoseconds.

| Values of n | Range of time in nanoseconds | Average |
| ---: | ---: | ---: |
| 500 | 14.489 | 18.8186 |
| | 15.094 | |
| | 15.697 | |
| | 23.456 | |
| | 25.357 | |
| 1500 | 42.866 | 54.941 |
| | 43.469 | |
| | 44.074 | |
| | 67.62 | |
| | 76.676 | |
| 2500 | 70.035 | 93.4604 |
| | 71.242 | |
| | 87.544 | |
| | 115.92 | |
| | 122.561 | |

## References

Darwin, I.F. (2014). *Java cookbook: third edition.*
Sebastopol, CA: O'Reilly Media.

Goodrich M.T. and Tamassia R. (2015).
*Algorithm design and applications.* Hoboken, NJ: Wiley.

## Version History

| Version | Description |
| --- | --- |
| 1.0 | Original 2016 academic implementation and analysis, adapted to Markdown in December 2026. |

## Academic Context

- Course: CS627 — Design and Analysis of Algorithms
- Institution: Colorado Technical University
- Degree: Master of Science in Computer Science
- Concentration: Software Engineering
- Course grade: A

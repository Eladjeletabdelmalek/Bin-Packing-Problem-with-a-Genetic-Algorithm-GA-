#include <iostream>
#include <string>
#include <bits/stdc++.h>
int FitnessFunction(int k,int loadj,int capacity) {
    return (1/k)*((double)loadj/capacity);
}

// C++ program to find number of bins required using
// First Fit Decreasing algorithm.



int firstFit(int weight[], int n, int c)
{
    // Initialize result (Count of bins)
    int res = 0;

    // Create an array to store remaining space in bins
    // there can be at most n bins
    int bin_rem[n];

    // Place items one by one
    for (int i = 0; i < n; i++) {
        // Find the first bin that can accommodate
        // weight[i]
        int j;
        for (j = 0; j < res; j++) {
            if (bin_rem[j] >= weight[i]) {
                bin_rem[j] = bin_rem[j] - weight[i];
              
                break;
            }
        }

        // If no bin could accommodate weight[i]
        if (j == res) {
            bin_rem[res] = c - weight[i];
            res++;
        }
      
    }
    return res;
}


using namespace std;

/* Copy firstFit() from above */

// Returns number of bins required using first fit
// decreasing offline algorithm
int firstFitDec(int weight[], int n, int c)
{
    // First sort all weights in decreasing order
    sort(weight, weight + n, std::greater<int>());

    // Now call first fit for sorted items
    return firstFit(weight, n, c);
}

// Driver program

int main(){
    int k = 2;
    int loadj = 10;
    int capacity = 20;
    std::cout << FitnessFunction(k, loadj, capacity) << std::endl;
}
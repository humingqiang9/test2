#include <iostream>
#include <vector>
#include <algorithm>
#include <random>
#include <ctime>

int main() {
    // Create a vector with some sample data
    std::vector<int> numbers = {3, 5, 1, 8, 2, 9, 4, 6, 7};

    // Find the maximum element using std::max_element
    auto max_it = std::max_element(numbers.begin(), numbers.end());

    // Check if the vector is not empty
    if (max_it != numbers.end()) {
        int max_value = *max_it;
        std::cout << "The maximum number in the array is: " << max_value << std::endl;
    } else {
        std::cout << "The array is empty." << std::endl;
    }

    return 0;
}
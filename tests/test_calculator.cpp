#include <iostream>
#include "calculator.h"

int main() {
    Calculator calc;
    
    int result1 = calc.add(2, 3);
    int result2 = calc.subtract(5, 3);
    
    if (result1 == 5 && result2 == 2) {
        std::cout << "All tests passed!" << std::endl;
        return 0;
    } else {
        std::cout << "Tests failed!" << std::endl;
        return 1;
    }
}
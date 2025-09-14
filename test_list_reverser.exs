# Test script for list_reverser.ex

# Load the module
Code.require_file("list_reverser.ex")

# Test the function
IO.puts("Testing ListReverser.reverse/1")

result1 = ListReverser.reverse([1, 2, 3])
IO.inspect(result1)

result2 = ListReverser.reverse([])
IO.inspect(result2)

result3 = ListReverser.reverse([:a, :b, :c, :d])
IO.inspect(result3)

IO.puts("All tests completed!")
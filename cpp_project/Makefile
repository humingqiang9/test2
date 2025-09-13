# Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -g
INCLUDES = -I./include
SRCDIR = src
BUILDDIR = build

# Source files (excluding main.cpp and test.cpp)
SOURCES = $(filter-out $(SRCDIR)/main.cpp $(SRCDIR)/test.cpp, $(wildcard $(SRCDIR)/*.cpp))
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Target executables
TARGET = $(BUILDDIR)/main
TEST_TARGET = $(BUILDDIR)/test

# Default target
all: build

# Build the main executable
build: $(TARGET)

$(TARGET): $(BUILDDIR)/main.o $(OBJECTS) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -o $@ $^

# Build the test executable
test: $(TEST_TARGET)

$(TEST_TARGET): $(BUILDDIR)/test.o $(OBJECTS) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -o $@ $^

# Compile source files to object files
$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -c $< -o $@

# Create build directory
$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Clean build artifacts
clean:
	rm -rf $(BUILDDIR)

# Run the main program
run: build
	./$(TARGET)

# Run tests
run_test: test
	./$(TEST_TARGET)

.PHONY: all build test clean run run_test
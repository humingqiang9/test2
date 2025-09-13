# Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -Wall -Wextra -std=c++17
DEBUGFLAGS = -g -O0
RELEASEFLAGS = -O2

# Directories
SRCDIR = src
TESTDIR = tests
BUILDDIR = build
TARGET = $(BUILDDIR)/main
TESTTARGET = $(BUILDDIR)/test_main

# Find all source files
SOURCES = $(wildcard $(SRCDIR)/*.cpp)
TESTSOURCES = $(wildcard $(TESTDIR)/*.cpp)

# Object files
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)
TESTOBJECTS = $(TESTSOURCES:$(TESTDIR)/%.cpp=$(BUILDDIR)/%.o)

# Default target
all: build

# Create build directory
$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Build target - creates the main executable
build: $(BUILDDIR) $(TARGET)

$(TARGET): $(OBJECTS)
	$(CXX) $(CXXFLAGS) $(RELEASEFLAGS) -o $@ $^

# Test target - builds and runs tests
test: $(BUILDDIR) $(TESTTARGET)
	./$(TESTTARGET)

$(TESTTARGET): $(TESTOBJECTS)
	$(CXX) $(CXXFLAGS) $(DEBUGFLAGS) -o $@ $^

# Compile source files to object files
$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp
	mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(RELEASEFLAGS) -c $< -o $@

$(BUILDDIR)/%.o: $(TESTDIR)/%.cpp
	mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(DEBUGFLAGS) -c $< -o $@

# Clean target - removes build artifacts
clean:
	rm -rf $(BUILDDIR)
	
# Debug target - builds with debug flags
debug: CXXFLAGS += $(DEBUGFLAGS)
debug: build

.PHONY: all build test clean debug
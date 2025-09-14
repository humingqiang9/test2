# Simple Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -g
INCLUDES = -I./include

# Directories
SRCDIR = src
BUILDDIR = build
BINDIR = bin

# Source and object files
SOURCES = $(wildcard $(SRCDIR)/*.cpp)
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Source and object files for main (excluding test)
MAIN_SOURCES = $(filter-out $(SRCDIR)/test.cpp, $(SOURCES))
MAIN_OBJECTS = $(MAIN_SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Source and object files for test (excluding main)
TEST_SOURCES = $(filter-out $(SRCDIR)/main.cpp, $(SOURCES))
TEST_OBJECTS = $(TEST_SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Target executables
TARGET = $(BINDIR)/main
TEST_TARGET = $(BINDIR)/test

# Default target
.PHONY: all
all: build

# Build target - creates the main executable
.PHONY: build
build: directories $(TARGET)

$(TARGET): $(MAIN_OBJECTS)
	$(CXX) $(CXXFLAGS) -o $@ $^

# Test target - creates and runs tests
.PHONY: test
test: directories $(TEST_TARGET)
	./$(TEST_TARGET)

$(TEST_TARGET): $(TEST_OBJECTS)
	$(CXX) $(CXXFLAGS) -o $@ $^

# Compile source files to object files
$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp
	$(CXX) $(CXXFLAGS) $(INCLUDES) -c $< -o $@

# Create necessary directories
.PHONY: directories
directories:
	@mkdir -p $(BUILDDIR) $(BINDIR)

# Clean target - removes generated files
.PHONY: clean
clean:
	rm -rf $(BUILDDIR) $(BINDIR)

# Debug target - shows variables
.PHONY: debug
debug:
	@echo "Sources: $(SOURCES)"
	@echo "Objects: $(OBJECTS)"
	@echo "Target: $(TARGET)"
	@echo "Test Target: $(TEST_TARGET)"
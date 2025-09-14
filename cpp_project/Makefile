# Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -Wall -Wextra -std=c++17 -Iinclude
DEBUGFLAGS = -g -DDEBUG

# Directories
SRCDIR = src
INCDIR = include
BUILDDIR = build

# Source files
SOURCES = $(wildcard $(SRCDIR)/*.cpp)
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Executables
TARGET = $(BUILDDIR)/main
TEST_TARGET = $(BUILDDIR)/test

# Test source (exclude from main build)
TEST_SOURCE = $(SRCDIR)/test.cpp
MAIN_SOURCES = $(filter-out $(TEST_SOURCE), $(SOURCES))
MAIN_OBJECTS = $(MAIN_SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Test object files (exclude main.cpp from test)
TEST_SOURCES = $(filter-out $(SRCDIR)/main.cpp, $(SOURCES))
TEST_OBJECTS = $(TEST_SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Default target
all: build

# Build target - creates the main executable
build: $(TARGET)

$(TARGET): $(MAIN_OBJECTS) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -o $@ $^

# Test target - builds and runs tests
test: $(TEST_TARGET)
	./$(TEST_TARGET)

$(TEST_TARGET): $(TEST_OBJECTS) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -o $@ $^

# Compile source files to object files
$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp
	@mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -c $< -o $@

# Create build directory
$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Clean target - removes build artifacts
clean:
	rm -rf $(BUILDDIR)

# Debug target - builds with debug flags
debug: CXXFLAGS += $(DEBUGFLAGS)
debug: build

.PHONY: all build test clean debug
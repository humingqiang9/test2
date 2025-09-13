# Simple Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -g

# Directories
SRCDIR = src
TESTDIR = tests
BUILDDIR = build

# Targets
TARGET = $(BUILDDIR)/main
TESTTARGET = $(BUILDDIR)/test

# Source files
SOURCES = $(SRCDIR)/main.cpp
TESTSOURCES = $(TESTDIR)/test.cpp

# Default target
all: build

# Build target
build: $(TARGET)

$(TARGET): $(SOURCES)
	@mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -o $@ $<

# Test target
test: $(TESTTARGET)
	./$(TESTTARGET)

$(TESTTARGET): $(TESTSOURCES)
	@mkdir -p $(BUILDDIR)
	$(CXX) $(CXXFLAGS) -o $@ $<

# Clean target
clean:
	rm -rf $(BUILDDIR)

# Phony targets
.PHONY: all build test clean
CC = gcc
CFLAGS = -O0 -g
TARGET = challenge

# Add no-stack-protector to make it easier to analyze
CFLAGS += -fno-stack-protector

all: $(TARGET)

$(TARGET): challenge.c
	$(CC) $(CFLAGS) -o $(TARGET) challenge.c

clean:
	rm -f $(TARGET)

.PHONY: all clean

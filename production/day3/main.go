package main

import (
	"fmt"
)


func Small_letter(str string) string {
	byt := []byte(str)
	for i := 0; i < len(byt); i++ {
		if byt[i] >= 'A' && byt[i] <= 'Z' {
			byt[i] = byt[i] + 32
		}
	}
	return string(byt)
}


func Big_letter(str string) string {
	byt := []byte(str)
	for i := 0; i < len(byt); i++ {
		if byt[i] >= 'a' && byt[i] <= 'z' {
			byt[i] = byt[i] - 32
		}
	}
	return string(byt)
}


func main() {
	fmt.Println(Small_letter("HELLO"))
	fmt.Println(Big_letter("hello"))
}
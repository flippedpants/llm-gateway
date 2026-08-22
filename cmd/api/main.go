package main

import (
	"fmt"
	"net/http"
	"github.com/go-chi/chi/v5"
)

func main(){
	router := chi.NewRouter()

	router.Get("/", func(w http.ResponseWriter, r *http.Request){
		fmt.Fprintln(w, "Server is running.")
	})

	fmt.Println("Server started")

	http.ListenAndServe(":8000", router)
}
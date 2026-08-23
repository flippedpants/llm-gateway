package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"

	"github.com/go-chi/chi/v5"
	"github.com/joho/godotenv"
)

type Health struct {
	Status string `json:"status"`
}

func main() {
	err := godotenv.Load(); 
	if err != nil {
		log.Printf("Note: .env file not found or could not be loaded: %v. Using system environment variables.", err)
	}

	port := os.Getenv("PORT")
	if port == "" {
		port = "8000" // Default fallback port
		log.Printf("PORT environment variable not set. Defaulting to %s", port)
	}

	serverAddr := fmt.Sprintf(":%s", port)

	router := chi.NewRouter()

	router.Get("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintln(w, "Server is running.")
	})

	router.Get("/health", func(w http.ResponseWriter, r *http.Request) {
		health := Health{
			Status: "ok",
		}

		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(health)
	})

	log.Printf("Server starting on %s", serverAddr)
	if err := http.ListenAndServe(serverAddr, router); err != nil {
		log.Fatalf("Server failed to start: %v", err)
	}
}

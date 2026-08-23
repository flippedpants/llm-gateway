package dto

type CompletionRequest struct {
	Content string `json:"content"`
}

type CompletionResponse struct {
	ResponseText string `json:"response_text"`
	PromptTokenCount int `json:"prompt_token_count"`
	ResponseTokenCount int `json:"response_token_count"`
	TotalTokenCount int `json:"total_toke_count"`
}
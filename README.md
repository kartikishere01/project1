# AuthentiHire - AI-Powered Interview System

A full-stack web application that automatically conducts first-round interviews and evaluates candidate authenticity, confidence, and competency for recruiters.

## Features

- **Resume Upload & Parsing**: Upload PDF or text resumes and automatically extract structured information
- **Dynamic AI Interviews**: Conduct personalized 5-7 question interviews where each question adapts based on previous answers
- **Voice Input**: Use browser speech-to-text for natural answer recording
- **AI Evaluation**: Automatically evaluate answers for technical depth, clarity, and relevance
- **Authenticity Verification**: Flag inconsistencies between resume claims and interview responses
- **Confidence Analysis**: Analyze filler words and communication patterns
- **Recruiter Dashboard**: View all candidate results, scores, and transcripts in one place

## Tech Stack

- **Frontend**: React + TypeScript + Tailwind CSS
- **Backend**: Supabase (PostgreSQL database + Edge Functions)
- **AI**: OpenAI GPT-4o-mini for question generation and answer evaluation
- **Speech Recognition**: Browser Web Speech API

## Setup

### 1. Prerequisites

- Node.js 18+ installed
- Supabase project (already configured in this project)
- OpenAI API key

### 2. Configure OpenAI API Key

The application requires an OpenAI API key to function. You need to add your OpenAI API key to Supabase:

1. Get your OpenAI API key from https://platform.openai.com/api-keys
2. Go to your Supabase project dashboard
3. Navigate to Edge Functions → Secrets
4. Add a new secret:
   - Name: `OPENAI_API_KEY`
   - Value: Your OpenAI API key (starts with `sk-`)
5. Save the secret

Without this key, the resume parsing, question generation, and answer evaluation features will not work.

### 3. Install Dependencies

```bash
npm install
```

### 4. Run the Application

```bash
npm run dev
```

The application will be available at `http://localhost:5173`

## How It Works

### For Candidates

1. **Upload Resume**: Enter your name, email, and upload your resume (PDF or TXT)
2. **Start Interview**: The AI will analyze your resume and generate personalized questions
3. **Answer Questions**: Type your answers or use the microphone for voice input
4. **Get Results**: View your scores, feedback, and interview transcript

### For Recruiters

1. **View Dashboard**: Access the recruiter dashboard to see all completed interviews
2. **Review Candidates**: See overall scores, recommendations, and detailed breakdowns
3. **Check Authenticity**: Review flagged inconsistencies between resumes and answers
4. **Read Transcripts**: Access full interview transcripts for each candidate

## Scoring System

- **Answer Quality (50%)**: Technical depth + Clarity + Relevance
- **Authenticity (30%)**: Resume verification and consistency checks
- **Confidence (20%)**: Communication clarity and filler word analysis

### Recommendations

- **Strong Hire**: Overall score ≥ 80
- **Hire**: Overall score ≥ 65
- **Maybe**: Overall score ≥ 50
- **No Hire**: Overall score < 50

## Database Schema

The application uses the following Supabase tables:

- `candidates`: Stores candidate profiles and resumes
- `interviews`: Tracks interview sessions and conversation history
- `interview_evaluations`: Stores per-answer evaluations
- `final_scores`: Aggregated scores and recommendations

## Edge Functions

- `parse-resume`: Extracts structured data from resume text
- `generate-question`: Creates dynamic interview questions based on context
- `evaluate-answer`: Analyzes and scores candidate answers
- `finalize-interview`: Calculates final scores and recommendations

## Browser Compatibility

Speech recognition requires a modern browser with Web Speech API support:
- Chrome/Edge (recommended)
- Safari 14.1+
- Firefox (limited support)

## Security

- All data is stored securely in Supabase with Row Level Security enabled
- Resume data is processed server-side via Edge Functions
- No sensitive information is exposed to the client

## Future Enhancements

- Video analysis for facial expressions and eye contact
- Multi-language support
- Custom interview templates
- Integration with ATS systems
- Advanced analytics and reporting


import { useState, useRef, useEffect } from "react";
import {
    Send,
    FileText,
    Bot,
    User,
    Plus,
    LoaderCircle
} from "lucide-react";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

import { sendMessage } from "./services/chat";
import "./App.css";

function App() {
    const [messages, setMessages] = useState([]);
    const [question, setQuestion] = useState("");
    const [loading, setLoading] = useState(false);

    const messagesEndRef = useRef(null);

    // Automatically scroll to the latest message
    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({
            behavior: "smooth"
        });
    }, [messages, loading]);

    // Send message to backend
    async function handleSend() {
        const userQuestion = question.trim();

        if (!userQuestion || loading) return;

        setMessages(prev => [
            ...prev,
            {
                role: "user",
                content: userQuestion
            }
        ]);

        setQuestion("");
        setLoading(true);

        try {
            const result = await sendMessage(userQuestion);

            setMessages(prev => [
                ...prev,
                {
                    role: "assistant",
                    content: result.answer,
                    sources: result.sources || []
                }
            ]);

        } catch (error) {
            console.error("Chat error:", error);

            setMessages(prev => [
                ...prev,
                {
                    role: "assistant",
                    content: "Sorry, something went wrong. Please try again.",
                    sources: []
                }
            ]);

        } finally {
            setLoading(false);
        }
    }

    // Send message when Enter is pressed
    function handleKeyDown(event) {
        if (event.key === "Enter" && !event.shiftKey) {
            event.preventDefault();
            handleSend();
        }
    }

    // Start a new conversation
    function startNewChat() {
        if (loading) return;

        setMessages([]);
        setQuestion("");
    }

    return (
        <div className="app-container">

            {/* Sidebar */}
            <aside className="sidebar">

                <div className="brand">
                    <div className="brand-icon">
                        <Bot size={24} />
                    </div>

                    <div>
                        <h2>SaralNepali</h2>
                        <p>Government Document Assistant</p>
                    </div>
                </div>

                <button
                    className="new-chat-btn"
                    onClick={startNewChat}
                    disabled={loading}
                >
                    <Plus size={18} />
                    New Chat
                </button>

                <div className="sidebar-info">
                    <h4>ABOUT SARALNEPALI</h4>

                    <p>
                        Understand official Nepali government
                        documents in simple language.
                    </p>
                </div>

                <div className="sidebar-footer">
                    <span className="status-dot"></span>
                    Passport Knowledge Base
                </div>

            </aside>

            {/* Main Content */}
            <main className="main-content">

                {/* Header */}
                <header className="topbar">

                    <div>
                        <h3>Document Assistant</h3>
                        <p>Ask questions about Nepali passports</p>
                    </div>

                    <span className="language-label">
                        Nepali · English
                    </span>

                </header>

                {/* Chat Area */}
                <section className="chat-area">

                    {messages.length === 0 ? (

                        /* Welcome Screen */
                        <div className="welcome-screen">

                            <div className="welcome-icon">
                                <Bot size={34} />
                            </div>

                            <h1>Namaste! 🙏</h1>

                            <h2>Welcome to SaralNepali</h2>

                            <p>
                                Ask questions about passport procedures,
                                required documents and application processes.
                                I'll explain official information in simple language.
                            </p>

                            <div className="suggestion-list">

                                <button
                                    onClick={() =>
                                        setQuestion(
                                            "साधारण राहदानी बनाउन आवश्यक कागजात के के हुन्?"
                                        )
                                    }
                                >
                                    <FileText size={18} />

                                    <span>
                                        राहदानी बनाउन के के कागजात चाहिन्छ?
                                    </span>
                                </button>

                                <button
                                    onClick={() =>
                                        setQuestion(
                                            "Passport banauna kun kun documents chaincha?"
                                        )
                                    }
                                >
                                    <FileText size={18} />

                                    <span>
                                        Passport documents in Romanized Nepali
                                    </span>
                                </button>

                                <button
                                    onClick={() =>
                                        setQuestion("What is a passport?")
                                    }
                                >
                                    <FileText size={18} />

                                    <span>
                                        What is a passport?
                                    </span>
                                </button>

                            </div>

                        </div>

                    ) : (

                        /* Messages */
                        <div className="messages-container">

                            {messages.map((message, index) => (

                                <div
                                    className={`message-row ${message.role}`}
                                    key={index}
                                >

                                    {/* Avatar */}
                                    <div className="message-avatar">

                                        {message.role === "user"
                                            ? <User size={18} />
                                            : <Bot size={18} />
                                        }

                                    </div>

                                    {/* Message Content */}
                                    <div className="message-content">

                                        <span className="message-role">
                                            {message.role === "user"
                                                ? "You"
                                                : "SaralNepali"
                                            }
                                        </span>

                                        {/* Markdown Rendering */}
                                        <div className="message-text">

                                            {message.role === "assistant" ? (

                                                <div className="assistant-markdown">

                                                    <ReactMarkdown
                                                        remarkPlugins={[remarkGfm]}
                                                    >
                                                        {message.content}
                                                    </ReactMarkdown>

                                                </div>

                                            ) : (

                                                message.content

                                            )}

                                        </div>

                                        {/* Sources */}
                                        {message.sources?.length > 0 && (

                                            <div className="sources">

                                                <h4>
                                                    <FileText size={15} />
                                                    Sources
                                                </h4>

                                                {message.sources.map(
                                                    (source, sourceIndex) => (

                                                        <div
                                                            className="source-item"
                                                            key={sourceIndex}
                                                        >
                                                            {source.document_id}
                                                            {" · Page "}
                                                            {source.page_number}
                                                        </div>

                                                    )
                                                )}

                                            </div>

                                        )}

                                    </div>

                                </div>

                            ))}

                            {/* Loading Indicator */}
                            {loading && (

                                <div className="message-row assistant">

                                    <div className="message-avatar">
                                        <Bot size={18} />
                                    </div>

                                    <div className="loading-message">

                                        <LoaderCircle
                                            size={18}
                                            className="spinner"
                                        />

                                        SaralNepali is thinking...

                                    </div>

                                </div>

                            )}

                            <div ref={messagesEndRef} />

                        </div>

                    )}

                </section>

                {/* Input Area */}
                <footer className="input-area">

                    <div className="input-wrapper">

                        <textarea
                            value={question}
                            onChange={event =>
                                setQuestion(event.target.value)
                            }
                            onKeyDown={handleKeyDown}
                            placeholder="Ask in Nepali, Romanized Nepali or English..."
                            rows={1}
                            disabled={loading}
                        />

                        <button
                            className="send-btn"
                            onClick={handleSend}
                            disabled={!question.trim() || loading}
                        >
                            <Send size={19} />
                        </button>

                    </div>

                    <p className="input-disclaimer">
                        SaralNepali may occasionally provide inaccurate information.
                        Verify important details with official documents.
                    </p>

                </footer>

            </main>

        </div>
    );
}

export default App;

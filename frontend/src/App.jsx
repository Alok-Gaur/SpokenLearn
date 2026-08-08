import { useState } from 'react'
import './App.css'

function App() {
	const [showPassword, setShowPassword] = useState(false)

	return (
		<main className="login-page">
			<section className="login-shell">
				<aside className="brand-panel">
					<div className="brand-badge">SpokenLearn</div>
					<h1>Speak with confidence, every day.</h1>
					<p>
						Practice real conversations, track progress, and build fluency with
						a calm, focused learning space.
					</p>

					<div className="feature-list">
						<div>
							<span className="feature-value">120+</span>
							<span className="feature-label">guided lessons</span>
						</div>
						<div>
							<span className="feature-value">24/7</span>
							<span className="feature-label">practice access</span>
						</div>
						<div>
							<span className="feature-value">4.9/5</span>
							<span className="feature-label">learner rating</span>
						</div>
					</div>
				</aside>

				<section className="form-panel" aria-label="Login form">
					<div className="form-card">
						<div className="form-header">
							<p className="eyebrow">Welcome back</p>
							<h2>Login to your account</h2>
							<p>
								Enter your details to continue learning and resume your progress.
							</p>
						</div>

						<form className="login-form">
							<label>
								<span>Email address</span>
								<input type="email" name="email" placeholder="you@example.com" />
							</label>

							<label>
								<span>Password</span>
								<div className="password-field">
									<input
										type={showPassword ? 'text' : 'password'}
										name="password"
										placeholder="Enter your password"
									/>
									<button
										type="button"
										className="ghost-button"
										onClick={() => setShowPassword((current) => !current)}
									>
										{showPassword ? 'Hide' : 'Show'}
									</button>
								</div>
							</label>

							<div className="form-meta">
								<label className="remember-me">
									<input type="checkbox" />
									<span>Remember me</span>
								</label>
								<a href="/">Forgot password?</a>
							</div>

							<button type="submit" className="primary-button">
								Sign in
							</button>
						</form>

						<p className="signup-text">
							Don’t have an account? <a href="/">Create one</a>
						</p>
					</div>
				</section>
			</section>
		</main>
	)
}

export default App

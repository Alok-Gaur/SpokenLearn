import { useState } from 'react'
import axios from "axios"
import { useNavigate} from "react-router-dom";
import toast from 'react-hot-toast';

function AuthForm({ mode }) {

  const navigate = useNavigate();

  const isRegister = mode === 'register'

  const [showPassword, setShowPassword] = useState(false)
  const [showConfirmPassword, setShowConfirmPassword] = useState(false)
  const [loading , setLoading] = useState(false);

  const [registerData , setRegisterData] = useState({
    email:"",
    password:"",
    confirmPassword:"",
    agreedToTerms: false,
  });

  const [loginData , setLoginData] = useState({
    email:"",
    password:"",
    rememberMe: false
  });

  const handleChange = (e) => {
    const { name , value , type , checked } = e.target;

    if(isRegister)
    {
        setRegisterData((prev) => ({
          ...prev,
          // Use 'checked' for checkbox inputs, 'value' for text/password inputs
          [name]: type === "checkbox" ? checked : value
        }));

    } else {
        setLoginData((prev) => ({
          ...prev ,
          [name]: type === "checkbox" ? checked : value
        }));
    }
    
  };

  const handleSubmit = async (e) => {
    e.preventDefault()

    if (isRegister) {

      //password validation
      if(registerData.password !== registerData.confirmPassword)
      {
        toast.error("Password do not match");
        return;
      }

      if(registerData.agreedToTerms === false)
      {
        toast.error("Terms and Condition not agreed");
        return;
      }

      try {
        setLoading(true);

        //extracting confirm password and keeping only other details 
        const { confirmPassword , agreedToTerms , ...payload } = registerData;

        const response = await axios.post('http://localhost:8000/api/v1/auth/register' , 
          payload
        )

        toast.success("Registered Successfully");
        navigate('/login');
        

      } catch (error) {
        console.log("Register Error: " , error);

        const detail = error.response?.data?.detail;

        //checking if detail is array or not = return true and false
        if( Array.isArray(detail) )
        {
          toast.error(detail[0]?.msg || "Registration failed");
        } else {
          toast.error(detail || "Registration failed");
        }

      } finally {
        setLoading(false);
      }
        

    } else {

      try {
        setLoading(true);

        const formData = new URLSearchParams();
        
        formData.append("username" , loginData.email);
        formData.append("password" , loginData.password);

        const response = await axios.post('http://localhost:8000/api/v1/auth/login', 
          formData,
          {
            headers: {
              "Content-Type": "application/x-www-form-urlencoded",
            }
          }
        );

        const token = response.data.access_token;

        localStorage.removeItem("accessToken");
        sessionStorage.removeItem("accessToken");

        if (loginData.rememberMe) {
          localStorage.setItem("accessToken", token);
        } else {
          sessionStorage.setItem("accessToken", token);
        }

        toast.success("Login Successfull");
        navigate("/home");

      } catch (error) {

        console.log("LoginError: ", error);

        const detail = error.response?.data?.detail;

        if( Array.isArray(detail))
        {
           toast.error(detail[0]?.msg || "Login failed");
        } else {
          toast.error(detail || "Login failed")
        }
        
      } finally {
        setLoading(false);
      }

    }
  }

  return (
    <section
      className="
        grid
        min-h-screen
        place-items-center
        bg-gradient-to-b
        from-slate-50
        to-slate-200
        p-5
        sm:p-8
        lg:p-10
      "
    >
      <div
        className="
          w-full
          max-w-[520px]
          rounded-2xl
          border border-slate-300/20
          bg-white/85
          p-6
          shadow-[0_20px_50px_rgba(15,23,42,0.08)]
          sm:p-8
          lg:p-10
        "
      >
        {/* Header */}

        <div>
          <p
            className="
              mb-2.5
              text-sm
              font-extrabold
              uppercase
              tracking-[0.14em]
              text-blue-600
            "
          >
            {isRegister ? 'Get started' : 'Welcome back'}
          </p>

          <h2
            className="
              text-3xl
              font-bold
              leading-tight
              tracking-[-0.04em]
              text-slate-900
              sm:text-4xl
            "
          >
            {isRegister
              ? 'Create your account'
              : 'Login to your account'}
          </h2>

          <p className="mt-3 leading-relaxed text-slate-600">
            {isRegister
              ? 'Create an account and start improving your speaking skills.'
              : 'Enter your details to continue learning and resume your progress.'}
          </p>
        </div>

        {/* Form */}

        <form
          onSubmit={handleSubmit}
          className="mt-7 grid gap-[18px]"
        >
          {/* Register only */}

          {/* Email */}

          <label className="grid gap-2.5">
            <span className="font-semibold text-slate-900">
              Email address
            </span>

            <input
              type="email"
              required
              name="email"
              value={
                isRegister ? registerData.email : loginData.email
              }
              onChange={handleChange}
              placeholder="you@example.com"
              className="
                w-full
                rounded-2xl
                border border-slate-300
                bg-white
                px-4 py-[15px]
                outline-none
                transition
                placeholder:text-slate-400
                focus:border-blue-600
                focus:ring-4
                focus:ring-blue-600/15
              "
            />
          </label>

          {/* Password */}

          <label className="grid gap-2.5">
            <span className="font-semibold text-slate-900">
              Password
            </span>

            <div className="flex gap-2.5">
              <input
                type={showPassword ? 'text' : 'password'}
                required
                name="password"
                value={
                  isRegister ? registerData.password : loginData.password
                }
                onChange={handleChange}

                placeholder={
                  isRegister
                    ? 'Create a password'
                    : 'Enter your password'
                }
                className="
                  min-w-0
                  flex-1
                  rounded-2xl
                  border border-slate-300
                  bg-white
                  px-4 py-[15px]
                  outline-none
                  transition
                  placeholder:text-slate-400
                  focus:border-blue-600
                  focus:ring-4
                  focus:ring-blue-600/15
                "
              />

              <button
                type="button"
                onClick={() =>
                  setShowPassword(!showPassword)
                }
                className="
                  rounded-xl
                  bg-slate-200
                  px-4
                  font-bold
                  text-slate-900
                  hover:bg-slate-300
                "
              >
                {showPassword ? 'Hide' : 'Show'}
              </button>
            </div>
          </label>

          {/* Confirm password */}

          {isRegister && (
            <label className="grid gap-2.5">
              <span className="font-semibold text-slate-900">
                Confirm password
              </span>

              <div className="flex gap-2.5">
                <input
                  type={
                    showConfirmPassword
                      ? 'text'
                      : 'password'
                  }
                  required
                  name="confirmPassword"
                  value={registerData.confirmPassword}
                  onChange={handleChange}

                  placeholder="Confirm your password"
                  className="
                    min-w-0
                    flex-1
                    rounded-2xl
                    border border-slate-300
                    bg-white
                    px-4 py-[15px]
                    outline-none
                    transition
                    placeholder:text-slate-400
                    focus:border-blue-600
                    focus:ring-4
                    focus:ring-blue-600/15
                  "
                />

                <button
                  type="button"
                  onClick={() =>
                    setShowConfirmPassword(
                      !showConfirmPassword
                    )
                  }
                  className="
                    rounded-xl
                    bg-slate-200
                    px-4
                    font-bold
                    text-slate-900
                    hover:bg-slate-300
                  "
                >
                  {showConfirmPassword ? 'Hide' : 'Show'}
                </button>
              </div>
            </label>
          )}

          {/* Login only */}

          {!isRegister && (
            <div className="flex items-center justify-between gap-4">
              <label className="flex items-center gap-2.5 text-slate-700">
                <input
                  type="checkbox"
                  name="rememberMe"
                  checked={loginData.rememberMe}
                  onChange={handleChange}
                  className="h-[18px] w-[18px] accent-blue-600"
                />

                Remember me
              </label>

              <a
                href="/forgot-password"
                className="font-bold text-blue-600 hover:underline"
              >
                Forgot password?
              </a>
            </div>
          )}

          {/* Register only */}

          {isRegister && (
            <label className="flex items-start gap-2.5 text-sm text-slate-600">
              <input
              required
                type="checkbox"
                name='agreedToTerms'
                checked={registerData.agreedToTerms}
                onChange={handleChange} 

                className="mt-1 h-[18px] w-[18px] accent-blue-600"
              />

              <span>
                I agree to the{' '}
                <a
                  href="/terms"
                  className="font-bold text-blue-600 hover:underline"
                >
                  Terms of Service
                </a>{' '}
                and{' '}
                <a
                  href="/privacy"
                  className="font-bold text-blue-600 hover:underline"
                >
                  Privacy Policy
                </a>
              </span>
            </label>
          )}

          {/* Submit */}

          <button
            type="submit"
            className="
              mt-1.5
              min-h-[54px]
              rounded-[14px]
              bg-gradient-to-br
              from-blue-600
              to-slate-900
              font-extrabold
              text-white
              shadow-[0_18px_30px_rgba(37,99,235,0.22)]
              transition
              hover:-translate-y-0.5
            "
          >
            {isRegister ? 'Create account' : 'Sign in'}
          </button>
        </form>

        {/* Bottom link */}

        <p className="mt-[18px] text-center text-slate-600">
          {isRegister
            ? 'Already have an account? '
            : "Don't have an account? "}

          <a
            href={isRegister ? '/login' : '/register'}
            className="font-bold text-blue-600 hover:underline"
          >
            {isRegister ? 'Sign in' : 'Create one'}
          </a>
        </p>
      </div>
    </section>
  )
}

export default AuthForm
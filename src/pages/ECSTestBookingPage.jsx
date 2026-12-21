// pages/ECSTestBookingPage.jsx — "Book your ECS Test" booking form (React).
// Full form (ECS card route, personal + contact details, test type, language,
// test centre with search + live map, date/time, terms) -> emailed to the team,
// then the candidate pays the total (£79) via PayPal Smart Buttons on the same page.
import React, { useState, useEffect, useRef, useMemo } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import {
  ClipboardCheck, User, Mail, Phone, MapPin, Calendar, Hash, Clock, Languages,
  CheckCircle2, ShieldCheck, MessageCircle, Search, CreditCard, Send,
} from 'lucide-react'
import Seo from '../components/Seo'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:4000'

// PayPal Client ID (public). Put it in .env as VITE_PAYPAL_CLIENT_ID (recommended).
const PAYPAL_CLIENT_ID =
  import.meta.env.VITE_PAYPAL_CLIENT_ID ||
  'ARuPIhLcIsJEFV31FGLhKUO2MACA02pk2RQ01dcQO94mzlEtXSGDFELElMVQNQ00b72mxKP1eNGzY6xz'

const TEST_FEE = 64
const ASSIST_FEE = 15
const TOTAL_FEE = 79
const money = (n) => `£${n.toFixed(2)}`

const ECS_CARD_GROUPS = [
  ['Entry level', [
    'Labourer Card', 'Electrical Labourer Card', 'Apprentice Card', 'Trainee Electrician Card',
    'Industry Placement Card (T-Level)', 'Experienced Worker (Gold Stripe – Temp)',
    'Provisional Installation Electrician',
  ]],
  ['Skilled / Gold cards', [
    'Installation Electrician (Gold)', 'Approved Electrician (Gold)', 'Registered Electrician (Gold)',
    'Technician (Gold)', 'Maintenance Electrician', 'Electrical Fitter',
    'Engineering Maintenance Electrician', 'Wireman / Panel Builder', 'Marine Electrician',
    'Auto Electrician', 'Electrical Product Service Engineer', 'Electrical Winder',
    'Distribution Networks Electrician', 'Radio / Television Electrician', 'Instruments Mechanic',
  ]],
  ['Supervisory & management', [
    'Site Supervisor', 'Site Manager', 'Contracts Manager', 'Project Manager',
    'Client Representative', 'Site Support Occupations',
  ]],
  ['Professional & qualified', [
    'Academically Qualified Person (AQP)', 'Professionally Qualified Person (PQP)',
  ]],
  ['FESS (Fire, Emergency & Security)', [
    'FESS Apprentice', 'FESS Labourer', 'FESS Systems Operative',
    'FESS Systems Technician / Engineer', 'Building Controls Installer / Engineer',
  ]],
  ['Network infrastructure & telecoms', [
    'Network Infrastructure Assistant', 'Network Infrastructure Installer', 'LV Jointer',
    'Telecommunications Fitter', 'Cellular Network Field Engineer',
    'Signal Distribution Specialist', 'Telecoms Operative',
  ]],
  ['AV, media & creative', [
    'AV Operative / AV Technician', 'Broadcast & Media Supervisor', 'Creative Production Operative',
    'Creative Production Technician', 'Creative Production Manager', 'ISCVE AV Engineer',
    'ISCVE Sound Engineer', 'AVIXA Commercial AV Integrator',
  ]],
  ['Other specialist & partner routes', [
    'Vehicle Installer', 'Gate Safe Installer', 'SLL Lighting Professional',
    'Portable Appliance Testing (PAT)',
  ]],
]

const TEST_TYPE_GROUPS = [
  ['CITB HS&E tests linked to ECS', [
    'CITB HS&E Operatives Test (for ECS)',
    'CITB HS&E Specialist / Supervisory (for ECS)',
    'CITB HS&E Managers & Professionals (for ECS)',
  ]],
  ['ECS / electrical knowledge assessments', [
    'Installation Electrician assessment', 'Approved Electrician assessment',
    'Maintenance Electrician assessment', 'Technician assessment',
  ]],
  ['FESS, network, AV and specialist routes', [
    'FESS test (Fire, Emergency & Security)', 'Network & telecoms assessment',
    'AV / media technical assessment', 'Other specialist ECS-related test',
  ]],
]

// [value, label]
const TEST_CENTRES = [
  ['London Stratford', 'London – Stratford'], ['London Croydon', 'London – Croydon'],
  ['London Wembley', 'London – Wembley'], ['London Hammersmith', 'London – Hammersmith'],
  ['London Canary Wharf', 'London – Canary Wharf'], ['London Enfield', 'London – Enfield'],
  ['London Ilford', 'London – Ilford'], ['London Romford', 'London – Romford'],
  ...[
    'Birmingham', 'Manchester', 'Leeds', 'Liverpool', 'Sheffield', 'Newcastle upon Tyne', 'Bristol',
    'Nottingham', 'Leicester', 'Coventry', 'Reading', 'Oxford', 'Cambridge', 'Southampton',
    'Portsmouth', 'Brighton', 'Milton Keynes', 'Luton', 'Peterborough', 'Norwich', 'Hull', 'York',
    'Blackpool', 'Preston', 'Bolton', 'Stoke-on-Trent', 'Derby', 'Plymouth', 'Exeter', 'Swindon',
    'Chelmsford', 'Maidstone', 'Bradford', 'Huddersfield', 'Oldham', 'Wolverhampton', 'Northampton',
    'Slough', 'Watford', 'Ipswich', 'Bournemouth', 'Poole', 'Cheltenham', 'Gloucester',
    'Warrington', 'Burnley', 'Carlisle',
    'Glasgow', 'Edinburgh', 'Aberdeen', 'Dundee', 'Inverness',
    'Cardiff', 'Swansea',
  ].map((c) => [c, c]),
  ['Newport Wales', 'Newport (Wales)'],
  ['Belfast', 'Belfast'],
  ['Online Assessment', 'Online / Remote Assessment'],
  ['Other', 'Other UK Test Centre'],
]

const APPLICATION_TYPES = ['New ECS card', 'Renewal', 'Upgrade']
const GENDER_OPTIONS = ['Male', 'Female', 'Other / prefer not to say']
const TEST_TIMES = ['Morning (09:00–12:00)', 'Afternoon (13:00–16:00)']

const mapQueryFor = (centre) => {
  if (!centre) return 'United Kingdom ECS test centre'
  if (centre === 'Online Assessment') return 'United Kingdom online ECS assessment'
  if (centre === 'Other') return 'United Kingdom ECS test centre'
  return `${centre} UK ECS test centre`
}

const initialForm = {
  ecsCard: '',
  applicationType: APPLICATION_TYPES[0],
  fullName: '',
  dob: '',
  niNumber: '',
  gender: '',
  streetAddress: '',
  townCity: '',
  postcode: '',
  mobile: '',
  email: '',
  confirmEmail: '',
  testType: '',
  testLanguage: 'English',
  testCentre: '',
  testDate: '',
  testTime: '',
  notes: '',
  agreeTerms: false,
}

function ECSTestBookingPage() {
  const [searchParams] = useSearchParams()
  const centreFromQuery = searchParams.get('centre') || ''
  const [form, setForm] = useState(() => ({ ...initialForm, testCentre: centreFromQuery }))
  const [centreSearch, setCentreSearch] = useState('')
  const [errors, setErrors] = useState({})
  const [submitting, setSubmitting] = useState(false)
  const [submitError, setSubmitError] = useState('')
  const [done, setDone] = useState(false)
  const [paid, setPaid] = useState(false)
  const [paypalError, setPaypalError] = useState('')

  const update = (field) => (e) => setForm((f) => ({ ...f, [field]: e.target.value }))

  const filteredCentres = useMemo(() => {
    const term = centreSearch.trim().toLowerCase()
    if (!term) return TEST_CENTRES
    return TEST_CENTRES.filter(([, label]) => label.toLowerCase().includes(term))
  }, [centreSearch])

  // Auto-select when the search narrows to a single centre
  useEffect(() => {
    if (centreSearch.trim() && filteredCentres.length === 1) {
      setForm((f) => ({ ...f, testCentre: filteredCentres[0][0] }))
    }
  }, [centreSearch, filteredCentres])

  const validate = () => {
    const errs = {}
    if (!form.ecsCard) errs.ecsCard = 'Please select your ECS card.'
    if (!form.fullName.trim()) errs.fullName = 'Full name is required.'
    if (!form.dob) errs.dob = 'Date of birth is required.'
    if (!/^[A-Za-z]{2}\s?\d{2}\s?\d{2}\s?\d{2}\s?[A-Za-z]$/.test(form.niNumber.trim())) {
      errs.niNumber = 'Enter a valid National Insurance number (e.g. QQ 12 34 56 C).'
    }
    if (!form.gender) errs.gender = 'Please select a gender option.'
    if (!form.streetAddress.trim()) errs.streetAddress = 'Street address is required.'
    if (!form.townCity.trim()) errs.townCity = 'Town / city is required.'
    if (!form.postcode.trim()) errs.postcode = 'Postcode is required.'
    if (!/^[0-9+()\s-]{7,}$/.test(form.mobile)) errs.mobile = 'Enter a valid mobile number.'
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) errs.email = 'Enter a valid email address.'
    if (form.confirmEmail.trim() !== form.email.trim()) errs.confirmEmail = 'Email addresses do not match.'
    if (!form.testType) errs.testType = 'Please select your test.'
    if (!form.testCentre) errs.testCentre = 'Please select a test centre.'
    if (!form.testDate) errs.testDate = 'Preferred test date is required.'
    if (!form.testTime) errs.testTime = 'Please choose a preferred time.'
    if (!form.agreeTerms) errs.agreeTerms = 'You must accept the booking terms.'
    setErrors(errs)
    if (Object.keys(errs).length) {
      // jump to the first error so the user can see what to fix
      setTimeout(() => {
        document.querySelector('[data-error="true"]')?.scrollIntoView({ behavior: 'smooth', block: 'center' })
      }, 0)
    }
    return Object.keys(errs).length === 0
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setSubmitError('')
    if (!validate()) return
    setSubmitting(true)
    try {
      const payload = {
        ...form,
        agreeTerms: form.agreeTerms ? 'Yes' : 'No',
        totalFee: money(TOTAL_FEE),
        // Legacy keys so the existing /api/book-test email template keeps working
        phone: form.mobile,
        testCategory: form.ecsCard,
        preferredCentre: form.testCentre,
        preferredDate: form.testDate,
      }
      const res = await fetch(`${API_URL}/api/book-test`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      })
      let data = null
      try { data = await res.json() } catch { /* no JSON body */ }
      if (!res.ok) throw new Error(data?.error || 'Something went wrong. Please try again.')
      setDone(true)
      window.scrollTo({ top: 0, behavior: 'smooth' })
    } catch (err) {
      setSubmitError(
        err.message === 'Failed to fetch'
          ? 'Could not reach the server. Please try again in a moment or contact us.'
          : err.message || 'Something went wrong. Please try again or contact us.'
      )
    } finally {
      setSubmitting(false)
    }
  }

  if (done) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-16 text-center">
        <div className="w-16 h-16 rounded-full bg-emerald-50 flex items-center justify-center mx-auto mb-5">
          <CheckCircle2 className="text-emerald-600" size={32} />
        </div>
        <h1 className="text-2xl font-bold text-slate-900 mb-2">Booking request received!</h1>
        <p className="text-slate-500 mb-6">
          Thanks {form.fullName.split(' ')[0] || ''}, we've received your ECS test booking request.
          Pay the total of <span className="font-semibold text-emerald-600">{money(TOTAL_FEE)}</span> below
          to lock in your slot. Our team will then confirm your test centre and time slot by email
          within 24 hours.
        </p>

        <FeeBox className="max-w-sm mx-auto mb-6 text-left" />

        {paid ? (
          <div className="bg-emerald-50 border border-emerald-200 text-emerald-800 rounded-xl px-5 py-4 max-w-md mx-auto text-sm font-semibold">
            ✅ Payment of {money(TOTAL_FEE)} received. Thank you! We'll confirm your slot by email shortly.
          </div>
        ) : (
          <>
            <PayPalButtons
              amount={TOTAL_FEE}
              description="ECS Test Booking + Booking Assistance"
              onSuccess={() => { setPaid(true); setPaypalError('') }}
              onError={() => setPaypalError('PayPal payment failed. Please try again or contact us.')}
            />
            {paypalError && <p className="text-rose-500 text-sm mt-2">{paypalError}</p>}
          </>
        )}

        <div className="mt-8 bg-emerald-50 border border-emerald-200 rounded-xl px-5 py-4 text-left max-w-md mx-auto">
          <p className="text-sm text-emerald-900">
            <span className="font-semibold">🎁 Bonus:</span> while you wait for your confirmed slot,
            you get free access to our full <span className="font-semibold">ECS mock test bank</span>{' '}
            (worth £60) so you can keep practising.
          </p>
        </div>

        <div className="mt-4">
          <Link to="/contact" className="inline-flex items-center gap-2 text-green-700 hover:underline text-sm font-medium">
            <MessageCircle size={16} /> Or contact us instead
          </Link>
        </div>
        <div className="mt-6">
          <Link to="/" className="text-slate-400 hover:underline text-sm">← Back to home</Link>
        </div>
      </div>
    )
  }

  return (
    <div className="max-w-3xl mx-auto px-4 py-10">
      <Seo
        title="Book CITB Test for ECS Card Online"
        description={`Book your CITB Health, Safety & Environment test for an ECS card online. Choose from 50+ UK test centres. Total cost ${money(TOTAL_FEE)} (test fee + booking assistance).`}
      />

      <div className="text-center mb-8">
        <div className="w-14 h-14 rounded-2xl bg-emerald-50 flex items-center justify-center mx-auto mb-4">
          <ClipboardCheck className="text-emerald-600" size={28} />
        </div>
        <h1 className="text-3xl font-bold text-slate-900">Book Your ECS / CITB Test</h1>
        <p className="text-slate-500 mt-2 max-w-xl mx-auto">
          Complete the form below. Once submitted, you can pay the total of {money(TOTAL_FEE)}{' '}
          ({money(TEST_FEE)} test fee + {money(ASSIST_FEE)} booking assistance) securely via PayPal,
          and we'll confirm your test centre and time slot by email.
        </p>
      </div>

      <div className="bg-emerald-50 border border-emerald-200 text-emerald-800 rounded-xl px-4 py-3 text-sm flex items-start gap-2 mb-8">
        <ShieldCheck size={18} className="mt-0.5 shrink-0" />
        <span>Your details are sent securely to our team for booking purposes only and are never shared with third parties.</span>
      </div>

      <form onSubmit={handleSubmit} noValidate className="bg-white rounded-2xl shadow-sm border border-slate-100 p-6 md:p-8 space-y-8">

        {/* Step 1 */}
        <section>
          <h2 className="text-lg font-bold text-slate-900 mb-4">Step 1: ECS card &amp; application type</h2>
          <div className="grid md:grid-cols-2 gap-5">
            <div className="md:col-span-2">
              <Field label="Which ECS card are you working towards?" icon={ShieldCheck} error={errors.ecsCard}>
                <select value={form.ecsCard} onChange={update('ecsCard')} className={inputClass(errors.ecsCard)}>
                  <option value="">-- Select ECS card or route --</option>
                  {ECS_CARD_GROUPS.map(([group, items]) => (
                    <optgroup key={group} label={group}>
                      {items.map((i) => <option key={i} value={i}>{i}</option>)}
                    </optgroup>
                  ))}
                </select>
              </Field>
            </div>

            <div className="md:col-span-2">
              <span className="text-sm font-medium text-slate-700 mb-2 block">Application type</span>
              <div className="flex flex-wrap gap-3">
                {APPLICATION_TYPES.map((t) => (
                  <label key={t} className={`flex items-center gap-2 px-4 py-2 rounded-lg border text-sm cursor-pointer transition ${form.applicationType === t ? 'border-emerald-500 bg-emerald-50 text-emerald-800' : 'border-slate-200 text-slate-600'}`}>
                    <input type="radio" name="applicationType" value={t} checked={form.applicationType === t}
                      onChange={update('applicationType')} className="accent-emerald-600" />
                    {t}
                  </label>
                ))}
              </div>
            </div>
          </div>
        </section>

        {/* Step 2 */}
        <section>
          <h2 className="text-lg font-bold text-slate-900 mb-4">Step 2: Personal details</h2>
          <div className="grid md:grid-cols-2 gap-5">
            <Field label="Full name (as shown on your ID)" icon={User} error={errors.fullName}>
              <input value={form.fullName} onChange={update('fullName')} type="text" placeholder="John Smith"
                className={inputClass(errors.fullName)} />
            </Field>
            <Field label="Date of birth" icon={Calendar} error={errors.dob}>
              <input value={form.dob} onChange={update('dob')} type="date" className={inputClass(errors.dob)} />
            </Field>
            <Field label="National Insurance (NI) number" icon={Hash} error={errors.niNumber}>
              <input value={form.niNumber} onChange={update('niNumber')} type="text" placeholder="QQ 12 34 56 C"
                className={inputClass(errors.niNumber)} />
            </Field>
            <Field label="Gender" icon={User} error={errors.gender}>
              <select value={form.gender} onChange={update('gender')} className={inputClass(errors.gender)}>
                <option value="">Select...</option>
                {GENDER_OPTIONS.map((g) => <option key={g} value={g}>{g}</option>)}
              </select>
            </Field>
          </div>
        </section>

        {/* Step 3 */}
        <section>
          <h2 className="text-lg font-bold text-slate-900 mb-4">Step 3: Contact details</h2>
          <div className="grid md:grid-cols-2 gap-5">
            <div className="md:col-span-2">
              <Field label="Street address" icon={MapPin} error={errors.streetAddress}>
                <input value={form.streetAddress} onChange={update('streetAddress')} type="text" placeholder="12 High Street"
                  className={inputClass(errors.streetAddress)} />
              </Field>
            </div>
            <Field label="Town / city" icon={MapPin} error={errors.townCity}>
              <input value={form.townCity} onChange={update('townCity')} type="text" placeholder="Manchester"
                className={inputClass(errors.townCity)} />
            </Field>
            <Field label="Postcode" icon={MapPin} error={errors.postcode}>
              <input value={form.postcode} onChange={update('postcode')} type="text" placeholder="M1 2AB"
                className={inputClass(errors.postcode)} />
            </Field>
            <Field label="Mobile" icon={Phone} error={errors.mobile}>
              <input value={form.mobile} onChange={update('mobile')} type="tel" placeholder="07123 456789"
                className={inputClass(errors.mobile)} />
            </Field>
            <Field label="Email" icon={Mail} error={errors.email}>
              <input value={form.email} onChange={update('email')} type="email" placeholder="john@example.com"
                className={inputClass(errors.email)} />
            </Field>
            <div className="md:col-span-2">
              <Field label="Confirm email" icon={Mail} error={errors.confirmEmail}>
                <input value={form.confirmEmail} onChange={update('confirmEmail')} type="email" placeholder="john@example.com"
                  className={inputClass(errors.confirmEmail)} />
              </Field>
            </div>
          </div>
        </section>

        {/* Step 4 */}
        <section>
          <h2 className="text-lg font-bold text-slate-900 mb-4">Step 4: CITB test details</h2>
          <div className="grid md:grid-cols-2 gap-5">
            <div className="md:col-span-2">
              <Field label="Select your CITB / ECS HS&E test" icon={ClipboardCheck} error={errors.testType}>
                <select value={form.testType} onChange={update('testType')} className={inputClass(errors.testType)}>
                  <option value="">-- Select test type --</option>
                  {TEST_TYPE_GROUPS.map(([group, items]) => (
                    <optgroup key={group} label={group}>
                      {items.map((i) => <option key={i} value={i}>{i}</option>)}
                    </optgroup>
                  ))}
                </select>
              </Field>
            </div>

            <Field label="Test language" icon={Languages}>
              <select value={form.testLanguage} onChange={update('testLanguage')} className={inputClass()}>
                <option value="English">English</option>
                <option value="Welsh (where available)">Welsh (where available)</option>
              </select>
            </Field>

            <Field label="Search test centre area (optional)" icon={Search}>
              <input value={centreSearch} onChange={(e) => setCentreSearch(e.target.value)} type="text"
                placeholder="e.g. Birmingham, Leeds, Glasgow" className={inputClass()} />
            </Field>

            <div className="md:col-span-2">
              <Field label="Preferred test centre (UK)" icon={MapPin} error={errors.testCentre}>
                <select value={form.testCentre} onChange={update('testCentre')} className={inputClass(errors.testCentre)}>
                  <option value="">-- Select ECS / CITB test centre --</option>
                  {filteredCentres.map(([value, label]) => <option key={value} value={value}>{label}</option>)}
                  {/* keep a centre passed via ?centre= selectable even if it isn't in the list */}
                  {form.testCentre && !TEST_CENTRES.some(([v]) => v === form.testCentre) && (
                    <option value={form.testCentre}>{form.testCentre}</option>
                  )}
                </select>
                {filteredCentres.length === 0 && (
                  <span className="text-xs text-slate-400 mt-1 block">No match — choose “Other UK Test Centre” or clear the search.</span>
                )}
                <Link to="/test-centre-finder" className="mt-1.5 inline-flex items-center gap-1 text-xs font-medium text-emerald-700 hover:underline">
                  <Search size={12} /> Not sure? Find your nearest centre
                </Link>
              </Field>
            </div>

            <div className="md:col-span-2 rounded-xl overflow-hidden border border-slate-200">
              <div className="px-4 py-2.5 bg-white border-b border-slate-200 text-sm text-slate-700 flex items-center gap-2">
                <MapPin size={15} className="text-orange-500" />
                {form.testCentre ? `Approximate location for: ${form.testCentre}` : 'Map updates when you choose a test centre'}
              </div>
              <iframe
                title="Test centre map"
                loading="lazy"
                className="w-full h-64 border-0"
                src={`https://maps.google.com/maps?q=${encodeURIComponent(mapQueryFor(form.testCentre))}&t=&z=${form.testCentre ? 12 : 5}&ie=UTF8&iwloc=&output=embed`}
              />
            </div>

            <Field label="Preferred test date" icon={Calendar} error={errors.testDate}>
              <input value={form.testDate} onChange={update('testDate')} type="date"
                min={new Date().toISOString().split('T')[0]} className={inputClass(errors.testDate)} />
            </Field>

            <Field label="Preferred time" icon={Clock} error={errors.testTime}>
              <select value={form.testTime} onChange={update('testTime')} className={inputClass(errors.testTime)}>
                <option value="">Select...</option>
                {TEST_TIMES.map((t) => <option key={t} value={t}>{t}</option>)}
              </select>
            </Field>

            <div className="md:col-span-2">
              <Field label="Anything else we should know? (optional)" icon={ClipboardCheck}>
                <textarea value={form.notes} onChange={update('notes')} rows={3} placeholder="Any access needs, re-sit info, etc."
                  className={inputClass() + ' resize-none'} />
              </Field>
            </div>
          </div>
        </section>

        {/* Terms + payment summary */}
        <section className="space-y-4">
          <div data-error={errors.agreeTerms ? 'true' : undefined}>
            <label className="flex items-start gap-2.5 text-sm text-slate-600 cursor-pointer">
              <input type="checkbox" checked={form.agreeTerms}
                onChange={(e) => setForm((f) => ({ ...f, agreeTerms: e.target.checked }))}
                className="mt-1 accent-emerald-600" />
              <span>
                I confirm this request is for a CITB HS&amp;E test or ECS-related assessment and I agree to the{' '}
                <a href="/terms-and-conditions" target="_blank" rel="noopener noreferrer"
                  className="text-emerald-700 underline">booking terms and conditions</a>.
              </span>
            </label>
            {errors.agreeTerms && <span className="text-xs text-rose-500 mt-1 block">{errors.agreeTerms}</span>}
          </div>

          <FeeBox title="Payment Summary" />
        </section>

        {submitError && (
          <div className="bg-rose-50 border border-rose-200 text-rose-700 text-sm rounded-lg px-4 py-3">{submitError}</div>
        )}

        <button
          type="submit"
          disabled={submitting}
          className="w-full flex items-center justify-center gap-2 bg-emerald-600 hover:bg-emerald-700 disabled:opacity-60 text-white font-semibold py-3.5 rounded-xl transition"
        >
          <Send size={18} /> {submitting ? 'Submitting...' : 'Submit & continue to payment'}
        </button>

        <p className="text-center text-sm text-slate-500">
          or{' '}
          <Link to="/contact" className="text-green-700 font-medium hover:underline">contact us</Link>
        </p>
      </form>
    </div>
  )
}

function FeeBox({ title = 'What you pay', className = '' }) {
  return (
    <div className={`bg-slate-50 border border-slate-200 rounded-xl px-5 py-4 ${className}`}>
      <h3 className="text-sm font-bold text-slate-900 mb-3 flex items-center gap-1.5">
        <CreditCard size={15} className="text-slate-400" /> {title}
      </h3>
      <div className="space-y-1.5 text-sm text-slate-600">
        <div className="flex justify-between"><span>ECS / CITB Test Fee</span><span>{money(TEST_FEE)}</span></div>
        <div className="flex justify-between"><span>Booking Assistance</span><span>{money(ASSIST_FEE)}</span></div>
        <div className="flex justify-between font-bold text-slate-900 pt-2 mt-2 border-t border-slate-200">
          <span>Total Payable</span><span>{money(TOTAL_FEE)}</span>
        </div>
      </div>
    </div>
  )
}

function inputClass(error) {
  return `w-full px-4 py-2.5 rounded-lg border ${error ? 'border-rose-400' : 'border-slate-200'} focus:outline-none focus:ring-2 focus:ring-emerald-500 text-slate-800 placeholder:text-slate-400 bg-slate-50 focus:bg-white transition`
}

function Field({ label, icon: Icon, error, children }) {
  return (
    <label className="block" data-error={error ? 'true' : undefined}>
      <span className="flex items-center gap-1.5 text-sm font-medium text-slate-700 mb-1.5">
        {Icon && <Icon size={14} className="text-slate-400" />} {label}
      </span>
      {children}
      {error && <span className="text-xs text-rose-500 mt-1 block">{error}</span>}
    </label>
  )
}

// PayPal Smart Buttons — amount is set automatically (no manual typing by the user).
function PayPalButtons({ amount, description, onSuccess, onError }) {
  const containerRef = useRef(null)
  const cbRef = useRef({ onSuccess, onError })
  cbRef.current = { onSuccess, onError }

  const [sdkReady, setSdkReady] = useState(typeof window !== 'undefined' && !!window.paypal)
  const [loadError, setLoadError] = useState(false)

  // Load PayPal SDK once
  useEffect(() => {
    if (window.paypal) { setSdkReady(true); return }
    let script = document.getElementById('paypal-sdk')
    if (!script) {
      script = document.createElement('script')
      script.id = 'paypal-sdk'
      script.src = `https://www.paypal.com/sdk/js?client-id=${PAYPAL_CLIENT_ID}&currency=GBP&intent=capture`
      script.async = true
      document.body.appendChild(script)
    }
    const onLoad = () => setSdkReady(true)
    const onErr = () => setLoadError(true)
    script.addEventListener('load', onLoad)
    script.addEventListener('error', onErr)
    return () => {
      script.removeEventListener('load', onLoad)
      script.removeEventListener('error', onErr)
    }
  }, [])

  // Render the buttons
  useEffect(() => {
    if (!sdkReady || !containerRef.current || !window.paypal) return
    const buttons = window.paypal.Buttons({
      style: { layout: 'vertical', shape: 'rect', label: 'pay' },
      createOrder: (data, actions) =>
        actions.order.create({
          purchase_units: [{
            description,
            amount: { currency_code: 'GBP', value: amount.toFixed(2) },
          }],
        }),
      onApprove: async (data, actions) => {
        const details = await actions.order.capture()
        cbRef.current.onSuccess?.(details)
      },
      onError: (err) => cbRef.current.onError?.(err),
    })
    buttons.render(containerRef.current)
    return () => { try { buttons.close() } catch { /* ignore */ } }
  }, [sdkReady, amount, description])

  if (loadError) {
    return <p className="text-rose-500 text-sm">Could not load PayPal. Please contact us to complete payment.</p>
  }
  return (
    <div className="max-w-xs mx-auto">
      {!sdkReady && <p className="text-slate-400 text-sm">Loading PayPal...</p>}
      <div ref={containerRef} />
    </div>
  )
}

export default ECSTestBookingPage

import React from 'react';
import { Text as NativeText } from 'react-native';
import { act, create } from 'react-test-renderer';

import App from '../App';
import { I18nProvider } from '../src/i18n';
import { AppStateProvider, useAppState } from '../src/core/appState';
import { dataset } from '../src/core/data';
import engine from '../src/core/engine';
import { clearAll, saveProfile, saveResult } from '../src/core/storage';

import HomeScreen from '../src/screens/HomeScreen';
import ExploreScreen from '../src/screens/ExploreScreen';
import AdvisorScreen from '../src/screens/AdvisorScreen';
import ProfileScreen from '../src/screens/ProfileScreen';
import PaymentsScreen from '../src/screens/PaymentsScreen';
import AdminScreen from '../src/screens/AdminScreen';
import WizardScreen from '../src/screens/WizardScreen';
import ResultsScreen from '../src/screens/ResultsScreen';
import CountryDetailScreen from '../src/screens/CountryDetailScreen';
import ResearchSourcesScreen from '../src/screens/ResearchSourcesScreen';
import { Button, PressableScale, Stepper } from '../src/components/ui';
import { FeeList, GoalTile, VisaCard } from '../src/components/cards';

jest.mock('expo-font', () => ({
  useFonts: () => [true],
  loadAsync: jest.fn(() => Promise.resolve()),
  isLoaded: jest.fn(() => true),
  isLoading: jest.fn(() => false),
  processFontFamily: jest.fn((family) => family),
}));
jest.mock('expo-splash-screen', () => ({
  preventAutoHideAsync: jest.fn(() => Promise.resolve()),
  hideAsync: jest.fn(() => Promise.resolve()),
}));
jest.mock('expo-haptics', () => ({
  impactAsync: jest.fn(() => Promise.resolve()),
  notificationAsync: jest.fn(() => Promise.resolve()),
  selectionAsync: jest.fn(() => Promise.resolve()),
  ImpactFeedbackStyle: { Light: 'light', Medium: 'medium', Heavy: 'heavy' },
  NotificationFeedbackType: { Success: 'success', Warning: 'warning', Error: 'error' },
}));
jest.mock('@react-native-async-storage/async-storage', () =>
  require('@react-native-async-storage/async-storage/jest/async-storage-mock'));
jest.mock('expo-secure-store', () => {
  const values = new Map();
  return {
    getItemAsync: jest.fn(async (key) => (values.has(key) ? values.get(key) : null)),
    setItemAsync: jest.fn(async (key, value) => values.set(key, value)),
    deleteItemAsync: jest.fn(async (key) => values.delete(key)),
  };
});

const navigation = {
  navigate: jest.fn(),
  goBack: jest.fn(),
  replace: jest.fn(),
  setOptions: jest.fn(),
};

const baseProfile = {
  ...engine.emptyProfile(),
  age: 31,
  educationId: 'master',
  languages: [{ testId: 'ielts', skills: { listening: 8, reading: 7.5, writing: 7, speaking: 7.5 } }],
  work: { ...engine.emptyProfile().work, totalYears: 6, overseasYears: 6, occupationCode: '21231' },
  funds: { availableUsd: 40000, cashUsd: 20000, assetsUsd: 20000 },
  adaptability: { relativeInCountry: false, priorStudyInCountry: false, priorWorkInCountry: false, eca: true },
  familySize: 2,
};

const assessed = engine.assess(dataset, baseProfile);

function renderWithProviders(element, { profile = baseProfile, result = null, privacyConsent = true } = {}) {
  let tree;
  act(() => {
    tree = create(
      <I18nProvider initialLang="fa">
        <AppStateProvider initialProfile={profile} initialResult={result} initialPrivacyConsent={privacyConsent}>
          {element}
        </AppStateProvider>
      </I18nProvider>,
    );
  });
  return tree;
}

function AssessmentRestoreProbe() {
  const { hasAssessment, profile } = useAppState();
  return <NativeText>{`${hasAssessment}:${profile.age}`}</NativeText>;
}

describe('Visayar app', () => {
  beforeEach(() => {
    jest.useFakeTimers();
  });

  afterEach(() => {
    jest.useRealTimers();
    jest.clearAllMocks();
  });

  it('deep renders the whole application shell in Persian', () => {
    let tree;
    act(() => {
      tree = create(<App />);
    });
    act(() => {
      jest.advanceTimersByTime(400);
    });
    expect(tree.toJSON()).toBeTruthy();
  });

  it('restores the previous assessment from local state after the app process restarts', async () => {
    await clearAll();
    await saveProfile(baseProfile);
    await saveResult(assessed, baseProfile);

    let tree;
    await act(async () => {
      tree = create(
        <I18nProvider initialLang="fa">
          <AppStateProvider>
            <AssessmentRestoreProbe />
          </AppStateProvider>
        </I18nProvider>,
      );
      for (let index = 0; index < 8; index += 1) await Promise.resolve();
    });

    expect(JSON.stringify(tree.toJSON())).toContain('true:31');
    await act(async () => tree.unmount());
    await clearAll();
  });

  it('does not restore an old assessment after the saved profile has changed', async () => {
    const changedProfile = { ...baseProfile, age: 32 };
    await clearAll();
    await saveProfile(changedProfile);
    await saveResult(assessed, baseProfile);

    let tree;
    await act(async () => {
      tree = create(
        <I18nProvider initialLang="fa">
          <AppStateProvider>
            <AssessmentRestoreProbe />
          </AppStateProvider>
        </I18nProvider>,
      );
      for (let index = 0; index < 8; index += 1) await Promise.resolve();
    });

    expect(JSON.stringify(tree.toJSON())).toContain('false:32');
    await act(async () => tree.unmount());
    await clearAll();
  });

  it('renders the home screen with the trust badge and calls to action', () => {
    const tree = renderWithProviders(<HomeScreen navigation={navigation} />);
    const text = JSON.stringify(tree.toJSON());
    expect(text).toContain('ویزایار');
    expect(text).toContain('تاریخ بازبینی ثبت‌شدهٔ داده‌ها');
    expect(text).toContain('هدف شما چیست؟');
    expect(text).toContain('ارزیابی من');
  });

  it('does not apply the Cafe Bazaar consent gate to the direct/Myket build', () => {
    const tree = renderWithProviders(<WizardScreen navigation={navigation} />, { privacyConsent: false });
    expect(tree.root.findAllByType(GoalTile)).toHaveLength(5);
  });

  it('lets users choose an assessment goal before checking payment at calculation time', () => {
    const tree = renderWithProviders(<HomeScreen navigation={navigation} />, { profile: engine.emptyProfile() });
    const workGoal = tree.root.findAllByType(GoalTile).find((tile) => tile.props.goalId === 'work');

    act(() => {
      workGoal.props.onPress();
    });

    expect(navigation.navigate).toHaveBeenCalledWith('Wizard', { from: 'home', goal: 'work' });
    expect(navigation.navigate).not.toHaveBeenCalledWith('Payments');
  });

  it('renders the curated migration-source library in Persian and English', () => {
    const persian = renderWithProviders(<ResearchSourcesScreen navigation={navigation} />);
    expect(JSON.stringify(persian.toJSON())).toContain('منابع معتبر مهاجرت');
    expect(JSON.stringify(persian.toJSON())).toContain('آمار مهاجرت، کمبود نیروی کار و قوانین ویزا سه نوع داده متفاوت‌اند');

    let english;
    act(() => {
      english = create(
        <I18nProvider initialLang="en">
          <AppStateProvider initialProfile={baseProfile}>
            <ResearchSourcesScreen navigation={navigation} />
          </AppStateProvider>
        </I18nProvider>,
      );
    });
    expect(JSON.stringify(english.toJSON())).toContain('Trusted migration sources');
    expect(JSON.stringify(english.toJSON())).toContain('IOM Global Migration Data Portal');
  });

  it('renders every tab screen without crashing', () => {
    renderWithProviders(<ExploreScreen navigation={navigation} />);
    renderWithProviders(<ProfileScreen navigation={navigation} />);
    renderWithProviders(<AdvisorScreen navigation={navigation} />);
    renderWithProviders(<ExploreScreen navigation={navigation} profile={baseProfile} result={assessed} />);
    renderWithProviders(<AdvisorScreen navigation={navigation} profile={baseProfile} result={assessed} />);
  });

  it('renders the manual payment panel and all discounted assessment bundles', () => {
    const tree = renderWithProviders(<PaymentsScreen navigation={navigation} />);
    const text = JSON.stringify(tree.toJSON());
    expect(text).toContain('اعتبار ارزیابی');
    expect(text).toContain('۶۰۰٬۰۰۰ تومان');
    expect(text).toContain('۱٬۲۰۰٬۰۰۰ تومان');
    expect(text).toContain('۲٬۵۰۰٬۰۰۰ تومان');
    expect(text).toContain('۴٬۵۰۰٬۰۰۰ تومان');
    expect(text).toContain('تخفیف ۳۳٫۳٪');
    expect(text).toContain('تخفیف ۳۰٫۶٪');
    expect(text).toContain('تخفیف ۳۷٫۵٪');
    expect(text).toContain('دوازده ارزیابی');
    expect(text).toContain('بارگذاری فیش واریزی');
    expect(text).toContain('تصویر فیش را از فایل‌های دستگاه انتخاب کنید');
    expect(text).not.toContain('اطلاعات کارت برای این نسخه تنظیم نشده است');
    expect(text).not.toContain('کد فعال‌سازی');
    expect(text).not.toContain('پیام‌رسان');
  });

  it('does not expose a mock admin panel preview or fabricated receipts', () => {
    const tree = renderWithProviders(<AdminScreen navigation={navigation} />);
    const text = JSON.stringify(tree.toJSON());
    expect(text).not.toContain('دیدن پیش‌نمایش پنل');
    expect(text).not.toContain('پیگیری آزمایشی');
    expect(text).not.toContain('دیدن نمونه رسید');
    expect(text).toContain('ورود امن');
  });

  it('starts a fresh wizard draft without changing the saved assessment profile', async () => {
    const tree = renderWithProviders(
      <><AssessmentRestoreProbe /><WizardScreen navigation={navigation} route={{ params: { goal: 'work' } }} /></>,
      { profile: baseProfile, result: assessed },
    );
    expect(JSON.stringify(tree.toJSON())).toContain('true:31');
    const next = tree.root.findAllByType(Button).at(-1);
    await act(async () => { await next.props.onPress(); });
    const age = tree.root.findAllByType(Stepper).find((item) => item.props.value === engine.emptyProfile().age);
    expect(age).toBeTruthy();
    act(() => age.props.onChange(40));
    expect(JSON.stringify(tree.toJSON())).toContain('true:31');
    act(() => tree.unmount());
    const another = renderWithProviders(<WizardScreen navigation={navigation} route={{ params: { goal: 'work' } }} />, { profile: baseProfile, result: assessed });
    await act(async () => { await another.root.findAllByType(Button).at(-1).props.onPress(); });
    expect(another.root.findAllByType(Stepper).some((item) => item.props.value === engine.emptyProfile().age)).toBe(true);
    act(() => another.unmount());
  });

  it('walks through all eight wizard steps', () => {
    let tree;
    act(() => {
      tree = create(
        <I18nProvider initialLang="fa">
          <AppStateProvider initialProfile={baseProfile} initialPrivacyConsent>
            <WizardScreen navigation={navigation} />
          </AppStateProvider>
        </I18nProvider>,
      );
    });
    expect(navigation.replace).not.toHaveBeenCalledWith('Payments');
    for (let step = 0; step < 7; step += 1) {
      const buttons = tree.root.findAllByType(Button);
      const next = buttons[buttons.length - 1];
      act(() => {
        next.props.onPress();
      });
    }
    const text = JSON.stringify(tree.toJSON());
    expect(text).toContain('محاسبه شانس قبولی');
  });

  it('opens a distinct goal-specific form without repeating the goal picker or mixing unrelated fields', () => {
    const cases = [
      { goal: 'work', heading: 'مسیر کاری', includes: 'شغل استاندارد', excludes: ['پذیرش قطعی دانشگاه دارم', 'سرمایه اولیه کسب‌وکار', 'درآمد ماهانه دورکاری'] },
      { goal: 'study', heading: 'مسیر تحصیلی', includes: 'پذیرش قطعی دانشگاه دارم', excludes: ['شغل استاندارد', 'سرمایه قابل سرمایه‌گذاری', 'درآمد ماهانه دورکاری'] },
      { goal: 'startup', heading: 'استارتاپ و کسب‌وکار', includes: 'سرمایه اولیه کسب‌وکار', excludes: ['پذیرش قطعی دانشگاه دارم', 'شغل استاندارد', 'درآمد ماهانه دورکاری'] },
      { goal: 'investment', heading: 'سرمایه‌گذاری', includes: 'سرمایه قابل سرمایه‌گذاری', excludes: ['پذیرش قطعی دانشگاه دارم', 'شغل استاندارد', 'درآمد ماهانه دورکاری'] },
      { goal: 'selfsponsored', heading: 'درآمد دورکاری', includes: 'درآمد ماهانه دورکاری', excludes: ['پذیرش قطعی دانشگاه دارم', 'شغل استاندارد', 'سرمایه قابل سرمایه‌گذاری'] },
    ];

    cases.forEach(({ goal, heading, includes, excludes }) => {
      const tree = renderWithProviders(
        <WizardScreen navigation={navigation} route={{ params: { from: 'home', goal } }} />,
        { profile: { ...engine.emptyProfile(), goal } },
      );
      const text = JSON.stringify(tree.toJSON());
      expect(text).toContain(heading);
      expect(text).toContain(includes);
      expect(text).not.toContain('هدف مهاجرت');
      excludes.forEach((label) => expect(text).not.toContain(label));
      act(() => tree.unmount());
    });
  });

  it('renders the results screen with a radar chart and country ranking', () => {
    const tree = renderWithProviders(<ResultsScreen navigation={navigation} />, {
      profile: baseProfile,
      result: assessed,
    });
    const text = JSON.stringify(tree.toJSON());
    expect(text).toContain('نتیجه ارزیابی');
    expect(text).toContain('نمودار قوت و ضعف پرونده');
    expect(text).toContain('کانادا');

    const advisorCard = tree.root.findAllByType(PressableScale).at(-1);
    act(() => advisorCard.props.onPress());
    expect(navigation.navigate).toHaveBeenCalledWith('Tabs', { screen: 'Advisor' });
  });

  it('does not present an unassessed Australian visa as a zero score or failed eligibility', () => {
    const visa = { visaId: 'au_189', visaNameFa: 'ویزا', visaNameEn: 'Visa', taglineFa: '', taglineEn: '', visaType: 'skilled', chance: 0, readiness: 0, achieved: 0, maxPoints: 100, passMark: 65, eligible: false, blockers: [], criteria: [] };
    const tree = renderWithProviders(<VisaCard visa={visa} australian showScore={false} expanded={false} onToggle={() => {}} />);
    const text = JSON.stringify(tree.toJSON());
    expect(text).not.toContain('نیازمند رفع شرط ورودی');
    expect(text).not.toContain('شاخص مقایسه‌ای');
    expect(text).not.toContain('آستانه مقایسه‌ای اپ');
    act(() => tree.unmount());
  });

  it('renders the country detail for every destination', () => {
    dataset.countries.forEach((country) => {
      const tree = renderWithProviders(
        <CountryDetailScreen navigation={navigation} route={{ params: { code: country.code } }} />,
        { profile: baseProfile, result: assessed },
      );
      expect(tree.toJSON()).toBeTruthy();
      tree.unmount();
    });
  });

  it('does not display unknown Malaysian costs and funds as zero', async () => {
    const tree = renderWithProviders(
      <CountryDetailScreen navigation={navigation} route={{ params: { code: 'MY' } }} />,
      { profile: baseProfile, result: null },
    );
    await act(async () => { await Promise.resolve(); });
    act(() => tree.root.findAllByType(PressableScale)[2].props.onPress());
    const text = JSON.stringify(tree.toJSON());
    expect(text).toContain('هزینه قابل محاسبه‌ای ثبت نشده است');
    expect(text).toContain('مشخص نشده؛ بررسی لازم است');
    expect(text).toContain('جمع اقلام قابل محاسبه، ناقص');
    await act(async () => tree.unmount());
  });

  it('displays conditions and exclusion from fee totals', () => {
    const tree = renderWithProviders(<FeeList lang="fa" costs={{ lines: [{
      labelFa: 'هزینه مشروط', labelEn: 'Conditional fee', noteFa: 'فقط در شرایط خاص',
      amount: 30, usd: 30, currency: 'USD', count: 1, verified: true, includeInTotal: false,
    }] }} />);
    const text = JSON.stringify(tree.toJSON());
    expect(text).toContain('در جمع محاسبه نشده');
    expect(text).toContain('فقط در شرایط خاص');
    act(() => tree.unmount());
  });

  it('shows an empty state before any assessment exists', () => {
    const tree = renderWithProviders(<ResultsScreen navigation={navigation} />, { profile: engine.emptyProfile() });
    const text = JSON.stringify(tree.toJSON());
    expect(text).toContain('هنوز ارزیابی‌ای ثبت نشده است');
  });
});

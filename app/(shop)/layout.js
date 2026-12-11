import { CartProvider } from '@/components/CartProvider'
import Header from '@/components/Header'
import Footer from '@/components/Footer'
import WhatsAppFloat from '@/components/WhatsAppFloat'
import { getCategories } from '@/lib/data'
import { isChristmas } from '@/lib/season'
import '../christmas.css'

// Shop pages are rebuilt at most every 5 minutes.
// Saving anything in /admin refreshes them straight away.
export const revalidate = 300

export default async function ShopLayout({ children }) {
  const categories = await getCategories()
  const festive = isChristmas()
  return (
    <CartProvider>
      <div className={festive ? 'xmas' : undefined}>
        <a href="#main" className="skip-link">
          Skip to content
        </a>
        <Header categories={categories} festive={festive} />
        <main id="main">{children}</main>
        <Footer categories={categories} />
        <WhatsAppFloat />
      </div>
    </CartProvider>
  )
}

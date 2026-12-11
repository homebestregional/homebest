// Christmas decorations. Pure markup: the pictures are CSS backgrounds in
// app/christmas.css, so a phone only downloads the pieces it shows.
// Every piece is decorative and hidden from screen readers.

export function Garland() {
  return (
    <>
      <div className="xmas-garland" aria-hidden="true" />
      <span className="xmas-baubles" aria-hidden="true" />
      <span className="xmas-bells" aria-hidden="true" />
    </>
  )
}

export function BannerSnow() {
  return (
    <>
      <div className="xmas-snowfall" aria-hidden="true" />
      <div className="xmas-side xmas-side-l" aria-hidden="true" />
      <div className="xmas-side xmas-side-r" aria-hidden="true">
        <span className="xmas-greeting" />
        <span className="xmas-snowman" />
      </div>
    </>
  )
}

export function SantaHat() {
  return <span className="xmas-hat" aria-hidden="true" />
}

// Snow lying along the bottom of the banner card
export function CardSnow() {
  return <span className="xmas-card-snow" aria-hidden="true" />
}

// On screens too narrow for the side art, the greeting sits under the card
export function BannerGreeting() {
  return <span className="xmas-greeting-inline" aria-hidden="true" />
}
